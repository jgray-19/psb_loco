"""A fitted BPM gain scales every model reading the scoreboard compares with the measurement."""

import numpy as np
import pandas as pd
import pytest

from loco_common.campaign import campaign_by_slug
from loco_common.model import DEFAULT_SEQUENCE_FILE, build_model
from scripts.predict_loco import dispersion, measured_targets, open_full_interface, predict

CAMPAIGN = "p23_p13_final"
GAIN = {"x": 0.07, "y": -0.04}


@pytest.mark.slow
def test_bpm_gains_scale_closed_orbit_and_dispersion():
    model = build_model(sequence_file=DEFAULT_SEQUENCE_FILE, campaign=campaign_by_slug(CAMPAIGN))
    deltas, absolute, pt, error = measured_targets(model, campaign_by_slug(CAMPAIGN))
    targets = (deltas[:1], absolute, pt, error)
    bpms = absolute[0.0].index
    gains = pd.Series({f"bpmgain.{p}.{b}": g for p, g in GAIN.items() for b in bpms})

    _, plain, _ = predict(lambda: open_full_interface(model), model, targets)
    _, gained, _ = predict(lambda: open_full_interface(model), model, targets, gains=gains)
    plain_dispersion, gained_dispersion = dispersion(plain), dispersion(gained)

    for plane, gain in GAIN.items():
        rows = plain["plane"] == plane
        np.testing.assert_allclose(gained.loc[rows, "model"], (1 + gain) * plain.loc[rows, "model"], rtol=1e-12)
        rows = plain_dispersion["plane"] == plane
        np.testing.assert_allclose(
            gained_dispersion.loc[rows, "model"], (1 + gain) * plain_dispersion.loc[rows, "model"], rtol=1e-10
        )


def test_bpm_roll_mixes_the_planes_by_the_fitted_angle():
    from scripts.predict_loco import read_out

    orbit = pd.DataFrame({"x": [1e-3, 2e-3], "y": [0.0, -1e-3]}, index=["BPM1", "BPM2"])
    theta = 0.02
    gains = pd.Series({"bpmroll.BPM1": theta, "bpmgain.x.BPM2": 0.1})

    read = read_out(orbit, gains)

    np.testing.assert_allclose(read.loc["BPM1", "x"], 1e-3 * np.cos(theta), rtol=1e-12)
    np.testing.assert_allclose(read.loc["BPM1", "y"], -1e-3 * np.sin(theta), rtol=1e-12)
    np.testing.assert_allclose(read.loc["BPM2"].to_numpy(), [1.1 * 2e-3, -1e-3], rtol=1e-12)
