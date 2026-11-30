"""POCO driver: fit PSB ring-3 magnet errors to the measured corrector-scan orbits.

One MAD-NG worker per (corrector, step) and, unless ``--batch-momenta``, per momentum.
``--fit-gains`` also fits a gain per BPM and plane and per corrector kick; ``--fit-bpm-roll`` adds a roll per BPM.
"""

from __future__ import annotations

import argparse
import json
import logging
from dataclasses import asdict
from pathlib import Path
from typing import TYPE_CHECKING

import pandas as pd
from accelmo.fitting.config import OutputConfig, SequenceConfig
from accelmo.machine.accelerators.psb import PSB
from accelmo.machine.accelerators.selection import add_selection_args, parse_selection
from accelmo.optimisers.levenberg_marquardt import LevenbergMarquardtConfig
from accelmo.poco.calibrated import CalibratedClosedOrbitFitter
from accelmo.poco.closed_orbit import ClosedOrbitFitter
from psb_md.error_model import ABSOLUTE_SIGMA, RELATIVE_SIGMA
from psb_md.error_model import knob_sigmas as error_model_sigmas
from psb_md.optimisation import write_optimisation_results

from loco_common.campaign import add_campaign_argument, campaign_by_slug
from loco_common.model import LocoModel, build_model
from poco.settings import CorrectorSetting, closed_orbit_series, count_data, scan_settings, standing_state

if TYPE_CHECKING:
    from collections.abc import Mapping, Sequence

    from accelmo.fitting.results import FitResult

logger = logging.getLogger(__name__)

#: Family name -> ((family, attribute) it frees, terminal name of its knobs, 1-sigma prior width or ``None``).
#: Widths are in the knob's units: integrated gradient (1/m, ~1.5 % of a QFO), roll (rad). ``None``: psb_md's error model.
FAMILIES: dict[str, tuple[tuple[str, str], str, float | None]] = {
    "quadrupoles": (("quad", "k1"), "dk1l", 5e-3),
    "bends": (("bend", "k0"), "dk0l", None),
    "quad_dy": (("quad", "dy"), "dy", None),
    "quad_tilt": (("quad", "tilt"), "tilt", 5e-3),
    "quad_k0s": (("quad", "k0s"), "dk0sl", None),
    "quad_k1s": (("quad", "k1s"), "dk1sl", None),
}

#: Fitted when ``--errors`` and ``--misalign`` are both absent.
DEFAULT_ERRORS = {"quad": {"k1"}}

#: 1-sigma gain priors: BPM readout is percent-level; the DHZ kicks are measured 0.71-0.93 of the model's.
SIGMA_BPM = 0.05
SIGMA_CORRECTOR = 0.3

#: 1-sigma prior on a BPM roll (rad).
SIGMA_BPM_ROLL = 1e-2

INITIAL_LAMBDA = 1e-3
MAX_ITERATIONS = 100


def selected_families(errors: Mapping, misalignments: Mapping) -> list[str]:
    """Names (keys of :data:`FAMILIES`) of the families *errors* and *misalignments* free."""
    selected = {
        (family, attribute)
        for selection in (errors, misalignments)
        for family, attributes in selection.items()
        for attribute in attributes
    }
    return [name for name, (selection, _, _) in FAMILIES.items() if selection in selected]


def run(
    settings: Sequence[CorrectorSetting],
    model: LocoModel,
    *,
    errors: Mapping[str, set[str]] | None = None,
    misalignments: Mapping[str, set[str]] | None = None,
    batch_momenta: bool = False,
    group_quadrupoles_by_cell: bool = False,
    differential_cell_tilt: bool = False,
    fit_gains: bool = False,
    fit_bpm_roll: bool = False,
    sigma_bpm: float = SIGMA_BPM,
    sigma_corrector: float = SIGMA_CORRECTOR,
    sigma_bpm_roll: float = SIGMA_BPM_ROLL,
    fit_corrector_gains: bool = True,
    corrector_gain_pattern: str | None = None,
    zero_mean_gain_pattern: str | None = None,
    knob_sigmas: Mapping[str, float] | None = None,
    max_iterations: int = MAX_ITERATIONS,
    initial_knobs: Mapping[str, float] | None = None,
    output_path: Path = Path("results/poco"),
) -> tuple[FitResult, list]:
    """Fit the selected knob families; return the result and every accepted iteration's ``(knobs, loss)``.

    *knob_sigmas* override each family's prior width (:data:`FAMILIES`).
    """
    if errors is None and misalignments is None:
        errors = DEFAULT_ERRORS
    errors = {family: set(attributes) for family, attributes in (errors or {}).items() if attributes}
    misalignments = {family: set(attributes) for family, attributes in (misalignments or {}).items() if attributes}
    families = selected_families(errors, misalignments)
    if not families:
        raise ValueError("No knob family enabled: there is nothing to fit")
    if fit_gains and "quad_tilt" not in families:
        raise ValueError("Fitting BPM gains requires quad tilts (--misalign quad:tilt): else the vertical gains absorb the vertical dispersion")
    if fit_bpm_roll and not fit_gains:
        raise ValueError("Fitting BPM rolls requires fitting gains (--fit-gains)")
    standing = standing_state(model)
    series = closed_orbit_series(settings, standing, batch_momenta=batch_momenta)
    accelerator = PSB(
        ring=model.ring,
        sequence_file=model.sequence_file,
        kinetic_energy=model.kinetic_energy,
        errors=errors,
        misalignments=misalignments,
        group_quadrupoles_by_cell=group_quadrupoles_by_cell,
        differential_cell_tilt=differential_cell_tilt,
    )
    family_widths = {
        FAMILIES[name][1]: width
        for name in families
        if (width := (knob_sigmas or {}).get(name, FAMILIES[name][2])) is not None
    }
    modelled = family_widths.keys() | RELATIVE_SIGMA.keys() | ABSOLUTE_SIGMA.keys()
    if fit_gains and (missing := [name for name in families if FAMILIES[name][1] not in modelled]):
        raise ValueError(f"A gain fit needs a width for {missing}: pass --knob-sigma FAMILY=VALUE")
    # Per-magnet error-model widths, except where a family width replaces them.
    prior = {
        knob: sigma
        for knob, sigma in error_model_sigmas(accelerator, standing).items()
        if knob.rpartition(".")[2] not in family_widths
    } | family_widths
    gain_options = {}
    if fit_gains:
        gain_options = {
            "sigma_bpm": sigma_bpm,
            "sigma_corrector": sigma_corrector,
            "kick_prefix": f"kbr{model.ring}",
            "fit_corrector_gains": fit_corrector_gains,
            "sigma_bpm_roll": sigma_bpm_roll if fit_bpm_roll else None,
            "corrector_gain_pattern": corrector_gain_pattern,
            "zero_mean_gain_pattern": zero_mean_gain_pattern,
        }
    fitter = (CalibratedClosedOrbitFitter if fit_gains else ClosedOrbitFitter)(
        accelerator=accelerator,
        sequence_config=SequenceConfig(magnet_range="$start/$end"),
        series=series,
        machine_state=standing,
        lm_config=LevenbergMarquardtConfig(
            max_iterations=max_iterations,
            initial_lambda=INITIAL_LAMBDA,
        ),
        initial_knob_strengths=dict(initial_knobs) if initial_knobs else None,
        knob_sigmas=prior,
        output_config=OutputConfig(run_log_root=output_path / "runlog"),
        **gain_options,
    )
    try:
        return fitter.run(), fitter.history
    finally:
        fitter.close()  # otherwise MAD's ``__del__`` tears the pipe down mid-message at exit


def parse_args(argv: Sequence[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    add_campaign_argument(parser)
    parser.add_argument("--sequence-file", type=Path, help="Default: the vendored ring-3 sequence.")
    parser.add_argument("--output", type=Path, default=Path("results/poco"))
    parser.add_argument("--correctors", nargs="+", help="Default: every corrector in the scan.")
    parser.add_argument(
        "--offsets", type=float, nargs="+",
        help="Corrector steps to keep (write negatives in decimal: -0.0001, not -1e-4). Default: all.",
    )
    parser.add_argument(
        "--rf-offsets", type=float, nargs="+", default=[0.0],
        help="RF-steering offsets (mm). More than nominal adds chroma-calibrated momenta and a dispersion orbit each.",
    )
    parser.add_argument(
        "--batch-momenta", action="store_true",
        help="One MAD-NG process per trim, fitting all its momenta, rather than per (trim, momentum).",
    )
    add_selection_args(parser, accelerator=PSB, errors_default=["quad:k1"])
    parser.add_argument(
        "--group-quadrupoles-by-cell", action="store_true",
        help="One knob for the two QFO of each cell (32 knobs per family, not 48).",
    )
    parser.add_argument(
        "--differential-cell-tilt", action="store_true",
        help="With --group-quadrupoles-by-cell: one roll per cell, QFO = -QDE (16 tilt knobs).",
    )
    parser.add_argument(
        "--fit-gains", action="store_true",
        help="Also fit a gain per BPM and plane and per corrector kick.",
    )
    parser.add_argument("--fit-bpm-roll", action="store_true", help="Also fit one roll per BPM (needs --fit-gains).")
    parser.add_argument("--sigma-bpm-roll", type=float, default=SIGMA_BPM_ROLL, help="1-sigma prior on a BPM roll (rad).")
    parser.add_argument("--sigma-bpm", type=float, default=SIGMA_BPM, help="1-sigma prior on a BPM gain.")
    parser.add_argument("--sigma-corrector", type=float, default=SIGMA_CORRECTOR, help="1-sigma prior on a corrector gain.")
    parser.add_argument("--no-corrector-gains", action="store_true", help="Fit only the BPM gains.")
    parser.add_argument(
        "--zero-mean-gain-pattern", default=None, metavar="REGEX",
        help="Hold the mean gain of the fitted correctors this regex fully matches at 0 (e.g. 'DVT.*'); the BPMs take the common scale.",
    )
    parser.add_argument(
        "--corrector-gain-pattern", default=None, metavar="REGEX",
        help="Give a gain only to the correctors this regex fully matches (e.g. 'DHZ.*'); the others' kicks are exact.",
    )
    parser.add_argument(
        "--knob-sigma", action="append", default=[], metavar="FAMILY=VALUE",
        help=f"1-sigma prior width of a family's knobs; one of {sorted(FAMILIES)}.",
    )
    parser.add_argument("--max-iterations", type=int, default=MAX_ITERATIONS)
    parser.add_argument("--initial-knobs", type=Path, help="knobs.csv of a fit to start from.")
    return parser.parse_args(argv)


def family_values(items: Sequence[str]) -> dict[str, float]:
    """``["quad_tilt=1e-2"]`` -> ``{"quad_tilt": 0.01}``."""
    return {name: float(value) for name, value in (item.split("=") for item in items)}


def write_results(
    output: Path, args: argparse.Namespace, result: FitResult, history: list, settings: Sequence[CorrectorSetting]
) -> None:
    output.mkdir(parents=True, exist_ok=True)
    write_optimisation_results(output / "knobs.csv", result.knobs, result.uncertainties, stage_name="loco_poco")
    (output / "history.json").write_text(json.dumps([{"knobs": knobs, "loss": loss} for knobs, loss in history]))
    if result.extra:
        gains = pd.DataFrame({"value": result.extra, "uncertainty": result.extra_uncertainties})
        gains.rename_axis("parameter").to_csv(output / "gains.csv")
    diagnostics = result.diagnostics
    summary = {
        # If MAD-NG rejects every trial state, the seed vector comes back without an error.
        "status": "complete" if diagnostics and (diagnostics.accepted_evaluations or 0) >= 2 else "no_valid_step",
        "diagnostics": asdict(diagnostics) if diagnostics else None,
        "n_settings": len(settings),
        # best_loss is chi^2 of the data plus the Gaussian priors on knobs and gains.
        "n_data": count_data(settings),
        "n_parameters": len(result.knobs) + len(result.extra or {}),
        "momenta": {f"{offset:g}": pt for offset, pt in sorted({(s.rf_offset, s.pt) for s in settings})},
        "args": vars(args),
    }
    (output / "summary.json").write_text(json.dumps(summary, indent=2, default=str))


def main(argv: Sequence[str] | None = None) -> None:
    args = parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    errors, misalignments = parse_selection(args.errors), parse_selection(args.misalign)

    campaign = campaign_by_slug(args.campaign)
    model = build_model(campaign=campaign, sequence_file=args.sequence_file)
    settings = scan_settings(
        campaign,
        model,
        args.rf_offsets,
        correctors=args.correctors,
        offsets=args.offsets,
    )
    if not settings:
        raise SystemExit("No corrector settings selected.")
    initial_knobs = (
        pd.read_csv(args.initial_knobs).set_index("knob")["value"].astype(float).to_dict()
        if args.initial_knobs
        else None
    )
    result, history = run(
        settings,
        model,
        errors=errors,
        misalignments=misalignments,
        batch_momenta=args.batch_momenta,
        group_quadrupoles_by_cell=args.group_quadrupoles_by_cell,
        differential_cell_tilt=args.differential_cell_tilt,
        fit_gains=args.fit_gains,
        fit_bpm_roll=args.fit_bpm_roll,
        sigma_bpm=args.sigma_bpm,
        sigma_corrector=args.sigma_corrector,
        sigma_bpm_roll=args.sigma_bpm_roll,
        fit_corrector_gains=not args.no_corrector_gains,
        corrector_gain_pattern=args.corrector_gain_pattern,
        zero_mean_gain_pattern=args.zero_mean_gain_pattern,
        knob_sigmas=family_values(args.knob_sigma),
        max_iterations=args.max_iterations,
        initial_knobs=initial_knobs,
        output_path=args.output,
    )
    write_results(args.output, args, result, history, settings)
    logger.info("POCO done: %d knobs from %d settings", len(result.knobs), len(settings))


if __name__ == "__main__":
    main()
