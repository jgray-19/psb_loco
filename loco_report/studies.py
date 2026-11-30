"""The pages that are not per-case: measured optics, scenarios."""

from __future__ import annotations

from typing import TYPE_CHECKING

from loco_common.case_names import LOCO_OPTICS_FITS, Page, parse_case
from loco_report import render
from loco_report.data import read_json
from loco_report.style import FAMILIES

if TYPE_CHECKING:
    from pathlib import Path

    from loco_common.campaign import Campaign

#: Figures the measured-optics page shows per configuration tab, against the tune-matched model.
OPTICS_FIGURES = (
    (
        "measured_beta",
        "measured beta against the matched model",
        "Measured beta from phase and from amplitude, against the tune-matched model.",
    ),
    (
        "measured_beat",
        "measured beta-beating against the matched model",
        "Measured beta-beating against the tune-matched model, both planes.",
    ),
    (
        "measured_coupling",
        "measured coupling amplitudes",
        "Measured |f1001| and |f1010| against the tune-matched model.",
    ),
    (
        "measured_phase",
        "measured phase advance against the matched model",
        "Measured phase advance between adjacent BPMs against the tune-matched model, "
        "both planes.",
    ),
)

#: Cross-campaign figures, drawn once for a whole direction.
COMPARISON_FIGURES = (
    (
        "comparison_beta_beat.png",
        "measured beta-beating against each model",
        "Measured beta-beating along s against each reference model, from phase "
        "(filled) and from amplitude (open).",
    ),
)


def tune_and_chroma_table(campaigns) -> str:
    """Natural tune and chromaticity, one row per configuration, against the matched model and both Dp/p calibrations."""
    rows = []
    for campaign in campaigns:
        summary = read_json(campaign.optics_dir / "summary.json")
        if not summary:
            rows.append([campaign.label, "_not analysed_", "", "", "", ""])
            continue
        measured, model = summary["measured"], summary["matched_model"]
        beta = [
            q / dq for q, dq in zip(model["qprime"], model["dq_dpt"], strict=True) if dq
        ]
        beta = sum(beta) / len(beta) if beta else 1.0
        orbit = [beta * v for v in measured["dq_dpt_closed_orbit"]]
        orbit_error = [beta * v for v in measured["dq_dpt_closed_orbit_error"]]
        rows.append(
            [
                campaign.label,
                f"{measured['natural_tunes'][0]:.5f} ± {measured['natural_tune_spread'][0]:.5f}",
                f"{measured['natural_tunes'][1]:.5f} ± {measured['natural_tune_spread'][1]:.5f}",
                f"{model['qprime'][0]:.3f} / {model['qprime'][1]:.3f}",
                f"{measured['qprime'][0]:.3f} ± {measured['qprime_error'][0]:.3f} / "
                f"{measured['qprime'][1]:.3f} ± {measured['qprime_error'][1]:.3f}",
                f"{orbit[0]:.3f} ± {orbit_error[0]:.3f} / "
                f"{orbit[1]:.3f} ± {orbit_error[1]:.3f}",
            ]
        )
    return render.table(
        [
            "configuration",
            "natural $Q_x$",
            "natural $Q_y$",
            "model $Q'_H$ / $Q'_V$",
            "measured $Q'_H$ / $Q'_V$ (XImeter)",
            "measured $Q'_H$ / $Q'_V$ (closed-orbit)",
        ],
        rows,
    )


def drive_table(campaign: Campaign) -> str:
    """What the AC dipole was driven at, per turn-by-turn folder."""
    summary = read_json(campaign.optics_dir / "summary.json")
    if not summary:
        return "_Not analysed._"
    rows = []
    for name, folder in summary["folders"].items():
        drive = folder["drive"]
        rows.append([
            f"`{name}`",
            f"{drive['measured_qxd']:.6f} / {drive['measured_qyd']:.6f}",
            f"{drive['configured_qxd']:.4f} / {drive['configured_qyd']:.4f}",
            f"{drive['spread_qxd']:.1e} / {drive['spread_qyd']:.1e}",
            str(drive["files"]),
        ])
    table = render.table(
        ["folder", "measured $q_{xd}$ / $q_{yd}$", "set", "spread", "acquisitions"],
        rows,
    )
    return f"{table}\n\nOptics from `{summary['reference_folder']}`."


def render_optics_page(campaigns, figure_root: Path, scenario_root: Path,
                       destination: Path) -> str:
    """Measured optics: each configuration against the tune-matched model."""
    prefix = render.prefix(figure_root, destination)
    scenario_prefix = render.prefix(scenario_root, destination)

    def tabs(builder) -> str:
        return render.tabbed(
            {campaign.label: builder(campaign) for campaign in campaigns}
        )

    blocks = [
        render.heading("Measured tunes"),
        tune_and_chroma_table(campaigns),
        render.heading("ACDipole config"),
        tabs(drive_table),
    ]

    comparison = [
        render.figure(name, alt, caption, scenario_prefix)
        for name, alt, caption in COMPARISON_FIGURES
        if (scenario_root / name).exists()
    ]
    if comparison:
        blocks += [render.heading("Across configurations"), "\n\n".join(comparison)]

    def model_figures(campaign: Campaign) -> str:
        directory = campaign.figures_dir(figure_root)
        found = [
            render.figure(
                str((directory / f"{stem}.png").relative_to(figure_root)),
                alt,
                caption,
                prefix,
            )
            for stem, alt, caption in OPTICS_FIGURES
            if (directory / f"{stem}.png").exists()
        ]
        return "\n\n".join(found)

    blocks += [render.heading("Measured against the model"), tabs(model_figures)]
    statement = (
        "PSB ring 3 · AC-dipole turn-by-turn and the tune/chroma scan · "
        f"{len(campaigns)} machine configurations, each against the same "
        "lattice tune-matched to the measurement. Every beta bar is omc3's "
        "propagated error added in quadrature to a bootstrap over the "
        "folder's AC-dipole kicks."
    )
    return render.page("Measured optics", statement, blocks)


#: What each scenario figure shows, per fit.
PERTURBATION_FIGURES = (
    ("scenario_perturbation_beta", "beta-beating difference from baseline",
     "Relative beta-beating from the measured phase, each scenario minus the "
     "unperturbed baseline at the same BPM."),
    ("scenario_perturbation_beta_amp", "amplitude beta difference from baseline",
     "The same quantity from the measured amplitude, which needs the BPM gains."),
    ("scenario_perturbation_phase", "phase advance difference from baseline",
     "Phase advance, BPM to BPM, each scenario minus the baseline."),
    ("scenario_perturbation_dispersion", "dispersion difference from baseline",
     "Dispersion, each scenario minus the baseline, in metres."),
    ("scenario_perturbation_coupling", "coupling difference from baseline",
     "Coupling RDT amplitudes, each scenario minus the baseline."),
)

TOP_SCENARIO_FIGURES = (
    ("scenario_tunes_chromas.png", "measured tune and chromaticity per scenario",
     "Measured tune and Q'H / Q'V, one group of bars per scenario."),
    ("scenario_perturbation_tunes.png", "tune and chromaticity shift per scenario",
     "Measured tune and chromaticity, each scenario minus the unperturbed baseline."),
)


def perturbation_intro(case: str, word: str) -> str:
    """What the two columns of the perturbation figures are, for one fit."""
    text = (
        "**Left:** measured, from each scenario's AC-dipole turn-by-turn, minus the "
        "baseline's value at the same BPM. Bars are omc3's error and the kick bootstrap, "
        "added in quadrature for the two scenarios.  \n"
        f"**Right:** optics at the BPMs of the lattice fitted with {word} (`{case}`) "
        "to each scenario, minus the baseline's fitted lattice. Bars are the left "
        "column's measured bars; the fit has none of its own.  \n"
    )
    if "gains" in word:
        text += (
            "**Amplitude beta:** left is rerun through harpy and omc3 with this fit's "
            "BPM gains divided out of the turn-by-turn data, one rerun per campaign, baseline included, "
            "with that campaign's own fitted gains. Right is the lattice beta, the same "
            "curves as the phase figure."
        )
    else:
        text += (
            "**Amplitude beta:** left is beta from the BPM amplitudes as measured, not "
            "corrected by any gain. Right is the lattice beta, the same curves as "
            "the phase figure."
        )
    return text


def render_scenario_page(campaigns, scenario_root: Path, modes,
                         destination: Path, page: Page) -> str:
    """The error-injection configurations against the unperturbed baseline, for one page's cases."""
    prefix = render.prefix(scenario_root, destination)
    blocks = []
    # The measured tune figures do not depend on the page; one page shows them.
    top = [
        render.figure(name, alt, caption, prefix)
        for name, alt, caption in TOP_SCENARIO_FIGURES
        if (scenario_root / name).exists()
    ]
    if top:
        blocks += [render.heading("Tune and chromaticity"), "\n\n".join(top)]

    tabs = {}
    for folder, case, word in LOCO_OPTICS_FITS:
        if case not in page.cases:
            continue
        found = [
            render.figure(f"{folder}/{stem}.png", alt, caption, prefix)
            for stem, alt, caption in PERTURBATION_FIGURES
            if (scenario_root / folder / f"{stem}.png").exists()
        ]
        if found:
            tabs[f"Fitted with {word}"] = (
                perturbation_intro(case, word) + "\n\n" + "\n\n".join(found)
            )
    if tabs:
        blocks += [render.heading("Effect of the perturbations"), render.tabbed(tabs)]

    knob_tabs = {}
    for mode in modes:
        for case in page.cases:
            word = parse_case(case).families_phrase
            directory = scenario_root / "scenario-comparison" / mode.slug / case
            found = [
                render.figure(
                    str((directory / f"knob_diffs_{suffix.lstrip('.')}.png")
                        .relative_to(scenario_root)),
                    f"fitted {family.word[:-1]} difference from baseline",
                    f"Fitted {family.word[:-1]} per magnet, each scenario minus "
                    "the unperturbed baseline.",
                    prefix,
                )
                for suffix, family in FAMILIES.items()
                if (directory / f"knob_diffs_{suffix.lstrip('.')}.png").exists()
            ]
            if found:
                knob_tabs[f"{mode.label}, {word}"] = "\n\n".join(found)
    if knob_tabs:
        blocks += [render.heading("Fitted gradients against the baseline"),
                   render.tabbed(knob_tabs)]

    baseline, *rest = campaigns
    statement = (
        f"PSB ring 3 · {baseline.label} as the unperturbed baseline, against "
        + ", ".join(campaign.label for campaign in rest)
        + ". The left column of each perturbation figure is measurement against "
        "measurement; the right is the same difference taken between the "
        "LOCO-fitted lattices."
    )
    return render.page(f"Scenario comparison, {page.title.lower()}", statement, blocks)


#: The vocabulary the pages use, defined once.
GLOSSARY = (
    ("working point", "One of the two quadrupole powerings the MD ran: normal "
     "tunes or inverted tunes. A nav section each."),
    ("configuration", "One machine state within a working point: the "
     "unperturbed baseline, or one of the three with an error injected. Four "
     "per working point, shown as the tabs on every results page. Called a "
     "*scenario* on the scenario-comparison page, where the baseline is "
     "subtracted from the other three."),
    ("case", "One fitted option within a page: which knob families the fit was "
     "allowed to move. The quadrupoles are always lumped to 32 knobs by cell."),
    ("delta orbit", "What the fit is scored against: a reference orbit is subtracted "
     "from both planes, so a constant kick is invisible and bends and quadrupole "
     "offsets are not fitted."),
    ("lumping", "*Lumped to 32 knobs by cell* ties the two QFO of a cell and "
     "leaves the QDE free."),
    ("gains", "A multiplicative error on a BPM reading (per BPM and plane) or on "
     "a corrector's kick. Only differences between correctors of one plane are "
     "determined; the priors set the overall scale."),
    ("POCO", "The closed-orbit fit: one MAD-NG worker per corrector "
     "setting, Levenberg-Marquardt over the same knobs."),
)


def render_method_page(directions) -> str:
    """What was measured and fitted, as statements, plus the vocabulary."""
    blocks = []
    for label, campaigns in directions:
        rows = []
        for campaign in campaigns:
            summary = read_json(campaign.optics_dir / "summary.json")
            measured = summary.get("measured", {})
            tunes = measured.get("natural_tunes")
            quads = summary.get("quad_settings", {})
            rows.append([
                campaign.label,
                f"{tunes[0]:.4f} / {tunes[1]:.4f}" if tunes else "—",
                f"{quads.get('kbrqf', float('nan')):.7f} / "
                f"{quads.get('kbrqd', float('nan')):.7f}" if quads else "—",
                campaign.summary,
            ])
        blocks += [
            render.heading(label, 3),
            render.table(
                ["configuration", "measured $Q_x$ / $Q_y$",
                 "QFO / QDE circuit, MAD $k_1$", "what it is"],
                rows,
            ),
        ]
    blocks.insert(0, render.heading("Configurations"))
    blocks += [
        render.heading("Vocabulary"),
        "\n\n".join(f"**{term}**\n: {text}" for term, text in GLOSSARY),
    ]
    statement = (
        "Statements only. What was measured, what was modelled, what was "
        "fitted. The conventions the axes are drawn in are on the "
        "[conventions page](reference/conventions.md)."
    )
    return render.page("Method", statement, blocks)
