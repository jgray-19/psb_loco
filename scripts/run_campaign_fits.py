"""Run the cases the report pages show, for one campaign (multi-momentum by default).

The cases are declared in :mod:`loco_common.case_names`; the slug ``<planes>__<families>__<lump>``
maps to the fitter's flags one-for-one. Serial by construction: each fit spawns one MAD-NG process
per corrector setting.

    uv run python scripts/run_campaign_fits.py --campaign p23_p13_final
    uv run python scripts/run_campaign_fits.py --campaign p23_p13_final --dry-run
"""

from __future__ import annotations

import argparse
import logging
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from loco_common.campaign import add_campaign_argument, campaign_by_slug
from loco_common.case_names import every_page_case, parse_case
from loco_common.fit_mode import add_fit_mode_argument, fit_mode_by_slug, result_is_valid

logger = logging.getLogger(__name__)

#: Which case family letter frees which ``--errors`` token.
ERROR_TOKENS = {"k1": "quad:k1", "k0s": "quad:k0s", "k1s": "quad:k1s"}
#: Which case family letter frees which ``--misalign`` token.
MISALIGN_TOKENS = {"t": "quad:tilt"}
#: Tilt width in a gain fit: at 5e-3 the inverted rolls reach 17 mrad rms with the same scores.
GAIN_TILT_SIGMA = "quad_tilt=1e-3"

#: Gain fits free BPM and corrector gains; the DVT mean gain is held at 0 (BPMs take the y scale).
ZERO_MEAN_GAINS = "DVT.*"


def command(
    slug: str,
    campaign: str,
    sequence_file: Path,
    output_root: Path,
    momentum_mode: str = "single",
) -> list[str]:
    case = parse_case(slug)
    mode = fit_mode_by_slug(momentum_mode)
    campaign_object = campaign_by_slug(campaign)
    rf_offsets = mode.rf_offsets_for(campaign_object)
    argv = [
        sys.executable, "-m", "poco.run_poco",
        "--campaign", campaign,
        "--sequence-file", str(sequence_file),
        "--output", str(output_root / slug),
    ]
    errors = [ERROR_TOKENS[f] for f in case.family_list if f in ERROR_TOKENS]
    misalign = [MISALIGN_TOKENS[f] for f in case.family_list if f in MISALIGN_TOKENS]
    argv += ["--errors", *(errors or ["none"])]
    if misalign:
        argv += ["--misalign", *misalign]
    if "g" in case.family_list:
        argv += ["--fit-gains", "--zero-mean-gain-pattern", ZERO_MEAN_GAINS, "--knob-sigma", GAIN_TILT_SIGMA]
        if "r" in case.family_list:
            argv += ["--fit-bpm-roll"]
    if case.lump != "none":
        argv += ["--group-quadrupoles-by-cell"]
    if rf_offsets != (0.0,):
        argv += ["--rf-offsets", *(f"{offset:g}" for offset in rf_offsets)]
    if mode.batch_momenta:
        argv += ["--batch-momenta"]
    return argv


def run_case(argv: list[str], destination: Path, log: Path) -> bool:
    """Run into a sibling staging directory and publish only a valid fit."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    staging_root = Path(tempfile.mkdtemp(prefix=f".{destination.name}.staging-", dir=destination.parent))
    staged = staging_root / destination.name
    staged_argv = argv.copy()
    staged_argv[staged_argv.index("--output") + 1] = str(staged)
    with log.open("w") as handle:
        result = subprocess.run(staged_argv, stdout=handle, stderr=subprocess.STDOUT, check=False)
    if result.returncode or not result_is_valid(staged):
        shutil.rmtree(staging_root)
        return False

    backup = destination.with_name(f".{destination.name}.previous")
    if backup.exists():
        shutil.rmtree(backup)
    if destination.exists():
        destination.replace(backup)
    staged.replace(destination)
    shutil.rmtree(staging_root)
    if backup.exists():
        shutil.rmtree(backup)
    return True


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    add_campaign_argument(parser, default="p23_p13_final")
    add_fit_mode_argument(parser)
    parser.add_argument("--sequence-file", type=Path, default=None)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--log-dir", type=Path, default=Path("/tmp/campaign_fits"))
    parser.add_argument("--cases", nargs="+", default=None, help="Case slugs; default is every page case.")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")

    from loco_common.model import DEFAULT_SEQUENCE_FILE

    campaign = campaign_by_slug(args.campaign)
    mode = fit_mode_by_slug(args.momentum_mode)
    sequence_file = args.sequence_file or DEFAULT_SEQUENCE_FILE
    default_root = mode.results_root(campaign)
    output_root = args.output or default_root
    args.log_dir.mkdir(parents=True, exist_ok=True)

    cases = args.cases or every_page_case()
    for slug in cases:
        argv = command(
            slug, campaign.slug, sequence_file, output_root, mode.slug,
        )
        if args.dry_run:
            print(" ".join(argv))
            continue
        destination = output_root / slug
        if result_is_valid(destination):
            logger.info("skip %s (already fitted)", slug)
            continue
        log = args.log_dir / f"{campaign.slug}__{mode.slug}__{slug}.log"
        logger.info("=== %s -> %s", slug, log)
        started = time.monotonic()
        succeeded = run_case(argv, destination, log)
        elapsed = time.monotonic() - started
        if not succeeded:
            logger.error("FAILED %s after %.0f s (see %s)", slug, elapsed, log)
        else:
            logger.info("done %s in %.0f s", slug, elapsed)


if __name__ == "__main__":
    main()
