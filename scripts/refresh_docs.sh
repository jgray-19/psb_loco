#!/bin/sh
# Full LOCO report pipeline for one direction's campaigns.
#
#     sh scripts/refresh_docs.sh inverted
#     sh scripts/refresh_docs.sh normal
#
# Each stage's
# stdout/stderr goes to its own file under .logs/, named with the $TAG prefix so
# a normal-tunes refresh cannot overwrite an inverted one. Independent
# (campaign, mode) work runs in parallel within a stage -- see the comment above
# each loop for why that stage in particular is safe to parallelise.
set -eu
cd "$(dirname "$0")/.."

mkdir -p .logs

DIRECTION="${1:?usage: $0 <inverted|normal>}"
TAG="$DIRECTION"

# One interpreter for every stage. A bare `python` resolves to whatever venv the
# shell has active, and sgd-magnet-tuner's .venv has no psb_md. Override with
# PYTHON=... if needed.
PYTHON="${PYTHON:-$(cd .. && pwd)/accpy/bin/python}"
[ -x "$PYTHON" ] || { echo "no interpreter at $PYTHON" >&2; exit 1; }

run() {
    name="$1"
    shift
    echo "==> ${name}"
    "$@" > ".logs/${TAG}_${name}.log" 2>&1
}

# Waits for every background job started since the last call, failing if any
# of them did. $1.. are the names to report on failure.
wait_all() {
    status=0
    for pid in $pids; do
        wait "$pid" || status=1
    done
    pids=""
    [ "$status" -eq 0 ] || { echo "one or more of: $* failed; see .logs/" >&2; exit 1; }
}

# The campaigns this direction's pages tab between, from the registry rather
# than a second hand-maintained list.
CAMPAIGNS=$("$PYTHON" -c "
from loco_common.campaign import INVERTED_PAGE_CAMPAIGNS, NORMAL_PAGE_CAMPAIGNS
groups = {'inverted': INVERTED_PAGE_CAMPAIGNS, 'normal': NORMAL_PAGE_CAMPAIGNS}
print(' '.join(c.slug for c in groups['$DIRECTION']))
")

# Clear cached artifacts so every stage is forced to regenerate from scratch.
# Comment this block out to reuse whatever is already on disk.
for campaign in $CAMPAIGNS; do
    rm -f "data/${campaign}_scan_points.parquet" "data/${campaign}_scan_orbits.parquet"
    rm -rf "results/optics/${campaign}"
    rm -rf "docs/assets/figures/${campaign}"
    for mode in single multi; do
        suffix="_${mode}"
        [ "$mode" = single ] && suffix=""
        rm -rf "results/matrix_${campaign}${suffix}"
    done
done
rm -rf "docs/assets/figures/scenarios/${DIRECTION}" "results/cross_campaign/${DIRECTION}"

# Stage 1: measured optics, first, one independent process per campaign -- each
# writes only under results/optics/<campaign>/, so these can run at once. Every
# campaign gets the full cleaned harpy/omc3 chain on its on-momentum folder
# (about an hour). This is also where each campaign's scan cache
# (data/<campaign>_scan_*.parquet) is rebuilt, before any later stage reads it
# concurrently.
pids=""
for campaign in $CAMPAIGNS; do
    run "measured_optics_${campaign}" "$PYTHON" scripts/measured_optics.py --campaign "$campaign" &
    pids="$pids $!"
done
wait_all measured_optics

# Stage 2 also reruns harpy/omc3 with the fitted BPM gains and rolls inverted (needs the fits first).
# Stage 2: the fit pipeline, one chain per campaign, every campaign at once.
# Only the multi-momentum fits are reported.
# predict_loco writes scoreboard.shard1of1.csv and only --merge turns that into
# the scoreboard.csv that loco_report's scores figure reads, so the merge is
# part of the chain, not optional.
for mode in multi; do
    pids=""
    for campaign in $CAMPAIGNS; do
        (
            run "run_campaign_fits_${campaign}_${mode}" "$PYTHON" scripts/run_campaign_fits.py --campaign "$campaign" --momentum-mode "$mode"
            run "predict_loco_${campaign}_${mode}"      "$PYTHON" scripts/predict_loco.py --campaign "$campaign" --momentum-mode "$mode"
            run "predict_merge_${campaign}_${mode}"     "$PYTHON" scripts/predict_loco.py --campaign "$campaign" --momentum-mode "$mode" --merge
            run "case_optics_${campaign}_${mode}"       "$PYTHON" scripts/case_optics.py --campaign "$campaign" --momentum-mode "$mode"
            run "gain_optics_${campaign}_${mode}"       "$PYTHON" scripts/measured_optics.py --campaign "$campaign" --case none__k1+t+g__bpm-family none__k1+t+g+r__bpm-family
        ) &
        pids="$pids $!"
    done
    wait_all "run_campaign_fits/predict_loco/case_optics (${mode})"
done

# Stage 3: combine this direction's cross-campaign comparison once (analysis),
# then draw it once (plotting). --direction keeps the run off the other
# direction's results, which this script has not refreshed.
run analyse_cross_campaign "$PYTHON" scripts/analyse_cross_campaign.py --direction "$DIRECTION"
run plot_cross_campaign "$PYTHON" scripts/plot_cross_campaign.py --direction "$DIRECTION"

# Stage 4: every figure and every page for this direction, in one call.
run report "$PYTHON" -m loco_report --direction "$DIRECTION"
