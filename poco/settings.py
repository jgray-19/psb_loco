"""Measured scan -> :class:`CorrectorSetting` (one orbit each) -> upstream ``ClosedOrbitSeries``."""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from typing import TYPE_CHECKING

import numpy as np
from accelmo.machine.accelerators.psb import PSB
from accelmo.poco.closed_orbit import (
    MEASUREMENT_COLUMNS,
    ClosedOrbitMeasurement,
    ClosedOrbitSeries,
    difference_orbit,
)

from loco_common.measured_response import (
    average_orbit_frames,
    cached_scan,
    global_reference_orbit,
    measured_orbits,
    pooled_intershot_noise,
)
from loco_common.momentum import chroma_pt_by_rf_offset
from loco_common.naming import lsa_k_to_rad, lsa_to_knob

if TYPE_CHECKING:
    from collections.abc import Mapping, Sequence

    import pandas as pd

    from loco_common.campaign import Campaign
    from loco_common.model import LocoModel

logger = logging.getLogger(__name__)

#: Label of the orbit taken with no corrector trimmed: a momentum's dispersion orbit.
UNTRIMMED = "(untrimmed)"


@dataclass(frozen=True)
class CorrectorSetting:
    """One measured absolute orbit: *knob* trimmed by *dk* from its standing value, at momentum *pt*; *reference* is the orbit it is differenced against."""

    corrector: str
    knob: str | None
    offset_k: float
    orbit: pd.DataFrame = field(repr=False)
    dk: float = 0.0
    rf_offset: float = 0.0
    pt: float = 0.0
    reference: pd.DataFrame | None = field(default=None, repr=False)

    @property
    def label(self) -> str:
        return f"{self.corrector}@{self.offset_k:+g},rf{self.rf_offset:+g}"


def standing_state(model: LocoModel) -> dict[str, float]:
    """The fitter's reference state: the campaign's quadrupole circuits plus the correctors.

    A delta orbit moves by 1e-3 relative with the standing correctors, so they are zeroed.
    """
    return {**model.tune_knobs, **dict.fromkeys(model.corrector_knobs, 0.0)}


def trim_settings(
    orbits: Mapping[tuple[str, float], pd.DataFrame],
    *,
    rf_offset: float = 0.0,
    pt: float = 0.0,
    reference: pd.DataFrame | None = None,
    correctors: Sequence[str] | None = None,
    offsets: Sequence[float] | None = None,
) -> list[CorrectorSetting]:
    """One setting per ``(corrector, offset_k)`` orbit, restricted to *correctors* and *offsets* when given."""
    return [
        CorrectorSetting(
            corrector=corrector,
            knob=lsa_to_knob(corrector),
            offset_k=float(offset_k),
            orbit=orbit,
            dk=float(offset_k) * lsa_k_to_rad(corrector),
            rf_offset=rf_offset,
            pt=pt,
            reference=reference,
        )
        for (corrector, offset_k), orbit in sorted(orbits.items())
        if (not correctors or corrector in correctors)
        and (not offsets or any(np.isclose(offset_k, o) for o in offsets))
    ]


def scan_settings(
    campaign: Campaign,
    model: LocoModel,
    rf_offsets: Sequence[float] = (0.0,),
    *,
    correctors: Sequence[str] | None = None,
    offsets: Sequence[float] | None = None,
) -> list[CorrectorSetting]:
    """Every absolute orbit the scan holds at *rf_offsets*, each carrying the one nominal-RF untrimmed orbit as its reference.

    Off nominal RF, the untrimmed acquisitions enter once, averaged: a momentum's dispersion orbit.
    """
    if 0.0 not in rf_offsets:
        raise ValueError("The nominal-RF (0 mm) scan is required as the momentum reference")
    points, orbit_by_path = cached_scan(campaign)
    intershot = pooled_intershot_noise(points, orbit_by_path)
    reference = global_reference_orbit(points, orbit_by_path, intershot)
    scan = {"points": points, "orbit_by_path": orbit_by_path, "intershot": intershot}
    momenta = (
        {0.0: 0.0}
        if tuple(rf_offsets) == (0.0,)
        else chroma_pt_by_rf_offset(
            campaign.chroma_file,
            rf_offsets,
            PSB(ring=model.ring, sequence_file=model.sequence_file, kinetic_energy=model.kinetic_energy),
        )
    )
    settings = []
    for offset in rf_offsets:
        orbits = measured_orbits(offset, **scan, delta=False)
        settings += trim_settings(
            {key: orbit for key, orbit in orbits.items() if key[1] != 0.0},
            rf_offset=offset,
            pt=momenta[offset],
            reference=reference,
            correctors=correctors,
            offsets=offsets,
        )
        if offset == 0.0:
            continue  # the reference itself: zero by construction
        untrimmed = [orbit for key, orbit in orbits.items() if key[1] == 0.0]
        if not untrimmed:
            raise ValueError(f"RF offset {offset:+g} mm has no untrimmed-corrector acquisition")
        settings.append(
            CorrectorSetting(
                corrector=UNTRIMMED,
                knob=None,
                offset_k=0.0,
                # Averaged, not summed: summing would average ERRX/ERRY instead of dividing by sqrt(N).
                orbit=average_orbit_frames(untrimmed),
                rf_offset=offset,
                pt=momenta[offset],
                reference=reference,
            )
        )
    return settings


def count_data(settings: Sequence[CorrectorSetting], planes: Sequence[str] = ("x", "y")) -> int:
    """Residuals the fit sums: finite values with a positive error, in each of *planes*, after the reference is subtracted."""
    total = 0
    for setting in settings:
        delta = difference_orbit(setting.orbit, setting.reference, tuple(planes), setting.label)
        for plane in planes:
            value, error = MEASUREMENT_COLUMNS[plane]
            total += int((np.isfinite(delta[value]) & (delta[error] > 0.0)).sum())
    return total


def closed_orbit_series(
    settings: Sequence[CorrectorSetting],
    standing: Mapping[str, float],
    *,
    batch_momenta: bool = False,
) -> list[ClosedOrbitSeries]:
    """One series per setting; with *batch_momenta* one per trim, holding every momentum it was measured at.

    A series' machine state is its corrector at *standing* plus ``dk``; ``accelmo`` works out the change from the
    fitter's own reference (*standing*).
    """
    groups: dict[tuple, list[CorrectorSetting]] = {}
    for index, setting in enumerate(settings):
        key = (setting.corrector, setting.dk) if batch_momenta else (index,)
        groups.setdefault(key, []).append(setting)
    series = []
    for group in groups.values():
        group.sort(key=lambda setting: setting.pt)
        first = group[0]
        series.append(
            ClosedOrbitSeries(
                measurements=tuple(ClosedOrbitMeasurement(orbit=s.orbit, pt=s.pt, reference=s.reference) for s in group),
                machine_state={first.knob: standing[first.knob] + first.dk} if first.knob else {},
                label=first.label if not batch_momenta else f"{first.corrector}@{first.offset_k:+g}",
            )
        )
    return series
