"""Acceptance: POCO recovers a known machine.

Compared on derived quantities (the loss, the closed orbit), not knobs: the closed-orbit null space is large (knobs came back 59-79% wrong with a good derived quantity).
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from loco_common.model import LocoModel
from loco_common.naming import lsa_to_knob

pytestmark = pytest.mark.slow

CORRECTORS = [
    "BR3.DHZ8L1", "BR3.DHZ9L1", "BR3.DHZ11L4", "BR3.DHZ12L4", "BR3.DHZ13L4", "BR3.DHZ14L1",
    "BR3.DVT2L4", "BR3.DVT6L4", "BR3.DVT8L1", "BR3.DVT9L1", "BR3.DVT12L4", "BR3.DVT13L4",
]


@pytest.fixture
def loco_model(sequence_file) -> LocoModel:
    """A bare ring-3 model: the fake machine carries its own state, not a campaign's."""
    return LocoModel(
        sequence_file=sequence_file,
        tune_knobs={},
        corrector_knobs={lsa_to_knob(corrector): 0.0 for corrector in CORRECTORS},
    )


def _rms(matrix: np.ndarray) -> float:
    return float(np.sqrt(np.mean(matrix**2)))


def _poco_settings(line, bpms, correctors, dk, err_y=1e-7):
    """Measured orbits of the same truth line as POCO settings: each kicked orbit with the nominal one as its reference."""
    import xtrack_tools as xtt

    from poco.settings import CorrectorSetting

    def orbit(corrector=None, step=0.0):
        if corrector is not None:
            element = line[corrector.lower()]
            vertical = "dvt" in corrector.lower()
            attribute = "ksl" if vertical else "knl"
            original = float(getattr(element, attribute)[0])
            getattr(element, attribute)[0] = original + (step if vertical else -step)
        table = xtt.xsuite_tws_to_ng(line.twiss(method="4d")).loc[bpms]
        if corrector is not None:
            getattr(element, attribute)[0] = original
        frame = pd.DataFrame(index=pd.Index(bpms, name="NAME"))
        frame["X"] = table["x"]
        frame["Y"] = table["y"]
        frame["ERRX"] = 1e-7
        frame["ERRY"] = err_y
        return frame

    reference = orbit()
    return [
        CorrectorSetting(
            corrector=corrector,
            knob="k" + corrector.replace(".", "").lower(),
            offset_k=dk,
            orbit=orbit(corrector, dk),
            dk=dk,
            reference=reference,
        )
        for corrector in correctors
    ]


def test_poco_reduces_the_delta_orbit_misfit_to_the_truth_machine(
    truth_line, bpm_names, loco_model, tmp_path
):
    """Fitted to delta orbits of a machine with known gradient errors, POCO ends far below its starting misfit.

    Asserted on the loss (the derived quantity), not the knobs: the closed-orbit null space is large.
    """
    from poco.run_poco import run as run_poco

    bpms = [name.upper() for name in bpm_names]
    dk = 5e-4  # a large trim, so the delta orbit is well above the BPM noise floor
    settings = _poco_settings(truth_line, bpms, CORRECTORS, dk)

    result, history = run_poco(
        settings,
        loco_model,
        max_iterations=10,
        group_quadrupoles_by_cell=True,
        output_path=tmp_path / "poco",
    )

    losses = [loss for _, loss in history]
    assert result.knobs and len(losses) > 1
    assert min(losses) < losses[0] / 10.0, f"misfit only went {losses[0]:.3e} -> {min(losses):.3e}"
