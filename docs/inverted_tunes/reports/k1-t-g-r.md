# Gradients, rolls, BPM and corrector gains and BPM rolls, lumped to 32 knobs by cell

PSB ring 3 · multi momentum · delta orbits · 4 machine configurations as tabs.

The previous option plus one roll per BPM, which mixes the horizontal and vertical readings of that BPM. The BPM roll is fitted only together with the gains.

## How to read the figures

| mark | meaning |
|---|---|
| <span style="color:#0072B2">■</span> case colour | Gradients, rolls, BPM and corrector gains and BPM rolls, lumped to 32 knobs by cell (gradients, rolls, BPM and corrector gains and BPM rolls free, lumped to 32 knobs by cell, fitted with delta orbits); the same colour in every figure on this page |
| dotted grey line | the machine-knob model before any fit, as sent to the fit (not drawn, and noted on the panel as *off scale*, when it dwarfs the fitted curves) |
| dashed dark grey line | the lattice matched to the measured tunes, the reference the optics figures are drawn against |
| black points with bars | measured, with their error |
| grey vertical dashes | the BPMs: where the ring is actually read |
| grey band | the statistical error of the measured residual |
| <span style="color:#0072B2">■</span> <span style="color:#D55E00">■</span> <span style="color:#009E73">■</span> bars | in the per-magnet knob figures only: QFO, QDE and bend, not the case (the panel title names the case) |
| circle / square | in the gains figure: horizontal / vertical BPM gain |

## Fitted knobs, per family

=== "Inverted tunes, 28th"

    | case | family | knobs | rms | max | median $\sigma$ | median $\lvert v\rvert/\sigma$ | above 1 |
    |---|---|---|---|---|---|---|---|
    | Gradients, rolls, BPM and corrector gains and BPM rolls, lumped to 32 knobs by cell | gradients \[% of nominal $k_1L$] | 32 of 48 | 1.12 | 2.41 | 0.12 | 6.38 | 45 of 48 |
    |  | rolls \[mrad] | 32 of 48 | 1.00 | 2.06 | 0.70 | 0.74 | 20 of 48 |

=== "Inverted tunes, QDE14 error"

    | case | family | knobs | rms | max | median $\sigma$ | median $\lvert v\rvert/\sigma$ | above 1 |
    |---|---|---|---|---|---|---|---|
    | Gradients, rolls, BPM and corrector gains and BPM rolls, lumped to 32 knobs by cell | gradients \[% of nominal $k_1L$] | 32 of 48 | 1.07 | 2.22 | 0.13 | 6.34 | 46 of 48 |
    |  | rolls \[mrad] | 32 of 48 | 1.09 | 2.58 | 0.70 | 1.11 | 25 of 48 |

=== "Inverted tunes, QDE14+QDE3 error"

    | case | family | knobs | rms | max | median $\sigma$ | median $\lvert v\rvert/\sigma$ | above 1 |
    |---|---|---|---|---|---|---|---|
    | Gradients, rolls, BPM and corrector gains and BPM rolls, lumped to 32 knobs by cell | gradients \[% of nominal $k_1L$] | 32 of 48 | 1.05 | 2.23 | 0.13 | 6.22 | 46 of 48 |
    |  | rolls \[mrad] | 32 of 48 | 1.27 | 3.34 | 0.70 | 0.87 | 17 of 48 |

=== "Inverted tunes, sextupoles on"

    | case | family | knobs | rms | max | median $\sigma$ | median $\lvert v\rvert/\sigma$ | above 1 |
    |---|---|---|---|---|---|---|---|
    | Gradients, rolls, BPM and corrector gains and BPM rolls, lumped to 32 knobs by cell | gradients \[% of nominal $k_1L$] | 32 of 48 | 1.09 | 2.23 | 0.12 | 6.95 | 46 of 48 |
    |  | rolls \[mrad] | 32 of 48 | 1.36 | 3.59 | 0.69 | 0.99 | 23 of 48 |

## Fitted knobs

=== "Inverted tunes, 28th"

    <figure markdown>
    ![gradient error per magnet against s](../../assets/figures/p23_p13_final/multi/k1-t-g-r/k1-t-g-r_dk1l_by_s.png)
    <figcaption>Fitted gradient error per magnet, one panel per case.</figcaption>
    </figure>

    <figure markdown>
    ![gradient error over its own error bar](../../assets/figures/p23_p13_final/multi/k1-t-g-r/k1-t-g-r_dk1l_significance.png)
    <figcaption>The same gradients as |value| / sigma, log scale.</figcaption>
    </figure>

    <figure markdown>
    ![quadrupole roll per magnet against s](../../assets/figures/p23_p13_final/multi/k1-t-g-r/k1-t-g-r_tilt_by_s.png)
    <figcaption>Fitted quadrupole roll per magnet, where rolls were free.</figcaption>
    </figure>

    <figure markdown>
    ![roll over its own error bar](../../assets/figures/p23_p13_final/multi/k1-t-g-r/k1-t-g-r_tilt_significance.png)
    <figcaption>The same rolls as |value| / sigma, log scale.</figcaption>
    </figure>

=== "Inverted tunes, QDE14 error"

    <figure markdown>
    ![gradient error per magnet against s](../../assets/figures/p23_p13_final_qde14/multi/k1-t-g-r/k1-t-g-r_dk1l_by_s.png)
    <figcaption>Fitted gradient error per magnet, one panel per case.</figcaption>
    </figure>

    <figure markdown>
    ![gradient error over its own error bar](../../assets/figures/p23_p13_final_qde14/multi/k1-t-g-r/k1-t-g-r_dk1l_significance.png)
    <figcaption>The same gradients as |value| / sigma, log scale.</figcaption>
    </figure>

    <figure markdown>
    ![quadrupole roll per magnet against s](../../assets/figures/p23_p13_final_qde14/multi/k1-t-g-r/k1-t-g-r_tilt_by_s.png)
    <figcaption>Fitted quadrupole roll per magnet, where rolls were free.</figcaption>
    </figure>

    <figure markdown>
    ![roll over its own error bar](../../assets/figures/p23_p13_final_qde14/multi/k1-t-g-r/k1-t-g-r_tilt_significance.png)
    <figcaption>The same rolls as |value| / sigma, log scale.</figcaption>
    </figure>

=== "Inverted tunes, QDE14+QDE3 error"

    <figure markdown>
    ![gradient error per magnet against s](../../assets/figures/p23_p13_final_qde14_qde3/multi/k1-t-g-r/k1-t-g-r_dk1l_by_s.png)
    <figcaption>Fitted gradient error per magnet, one panel per case.</figcaption>
    </figure>

    <figure markdown>
    ![gradient error over its own error bar](../../assets/figures/p23_p13_final_qde14_qde3/multi/k1-t-g-r/k1-t-g-r_dk1l_significance.png)
    <figcaption>The same gradients as |value| / sigma, log scale.</figcaption>
    </figure>

    <figure markdown>
    ![quadrupole roll per magnet against s](../../assets/figures/p23_p13_final_qde14_qde3/multi/k1-t-g-r/k1-t-g-r_tilt_by_s.png)
    <figcaption>Fitted quadrupole roll per magnet, where rolls were free.</figcaption>
    </figure>

    <figure markdown>
    ![roll over its own error bar](../../assets/figures/p23_p13_final_qde14_qde3/multi/k1-t-g-r/k1-t-g-r_tilt_significance.png)
    <figcaption>The same rolls as |value| / sigma, log scale.</figcaption>
    </figure>

=== "Inverted tunes, sextupoles on"

    <figure markdown>
    ![gradient error per magnet against s](../../assets/figures/p23_p13_final_sexts_on/multi/k1-t-g-r/k1-t-g-r_dk1l_by_s.png)
    <figcaption>Fitted gradient error per magnet, one panel per case.</figcaption>
    </figure>

    <figure markdown>
    ![gradient error over its own error bar](../../assets/figures/p23_p13_final_sexts_on/multi/k1-t-g-r/k1-t-g-r_dk1l_significance.png)
    <figcaption>The same gradients as |value| / sigma, log scale.</figcaption>
    </figure>

    <figure markdown>
    ![quadrupole roll per magnet against s](../../assets/figures/p23_p13_final_sexts_on/multi/k1-t-g-r/k1-t-g-r_tilt_by_s.png)
    <figcaption>Fitted quadrupole roll per magnet, where rolls were free.</figcaption>
    </figure>

    <figure markdown>
    ![roll over its own error bar](../../assets/figures/p23_p13_final_sexts_on/multi/k1-t-g-r/k1-t-g-r_tilt_significance.png)
    <figcaption>The same rolls as |value| / sigma, log scale.</figcaption>
    </figure>

## Gains

=== "Inverted tunes, 28th"

    <figure markdown>
    ![fitted BPM and corrector gains](../../assets/figures/p23_p13_final/multi/k1-t-g-r/k1-t-g-r_gains.png)
    <figcaption>Fitted gain per corrector (delta cases, mean DVT gain held at 0) and per BPM and plane, where gains were free. Circles and squares: horizontal and vertical BPM gain; one colour per case, as in the key above; error bars are 1 sigma. The rolls are always free in a gains case, otherwise the vertical BPM gains absorb the vertical dispersion.</figcaption>
    </figure>

    <figure markdown>
    ![fitted BPM roll against s](../../assets/figures/p23_p13_final/multi/k1-t-g-r/k1-t-g-r_bpm_rolls.png)
    <figcaption>Fitted roll per BPM, where BPM rolls were free; error bars are 1 sigma.</figcaption>
    </figure>

=== "Inverted tunes, QDE14 error"

    <figure markdown>
    ![fitted BPM and corrector gains](../../assets/figures/p23_p13_final_qde14/multi/k1-t-g-r/k1-t-g-r_gains.png)
    <figcaption>Fitted gain per corrector (delta cases, mean DVT gain held at 0) and per BPM and plane, where gains were free. Circles and squares: horizontal and vertical BPM gain; one colour per case, as in the key above; error bars are 1 sigma. The rolls are always free in a gains case, otherwise the vertical BPM gains absorb the vertical dispersion.</figcaption>
    </figure>

    <figure markdown>
    ![fitted BPM roll against s](../../assets/figures/p23_p13_final_qde14/multi/k1-t-g-r/k1-t-g-r_bpm_rolls.png)
    <figcaption>Fitted roll per BPM, where BPM rolls were free; error bars are 1 sigma.</figcaption>
    </figure>

=== "Inverted tunes, QDE14+QDE3 error"

    <figure markdown>
    ![fitted BPM and corrector gains](../../assets/figures/p23_p13_final_qde14_qde3/multi/k1-t-g-r/k1-t-g-r_gains.png)
    <figcaption>Fitted gain per corrector (delta cases, mean DVT gain held at 0) and per BPM and plane, where gains were free. Circles and squares: horizontal and vertical BPM gain; one colour per case, as in the key above; error bars are 1 sigma. The rolls are always free in a gains case, otherwise the vertical BPM gains absorb the vertical dispersion.</figcaption>
    </figure>

    <figure markdown>
    ![fitted BPM roll against s](../../assets/figures/p23_p13_final_qde14_qde3/multi/k1-t-g-r/k1-t-g-r_bpm_rolls.png)
    <figcaption>Fitted roll per BPM, where BPM rolls were free; error bars are 1 sigma.</figcaption>
    </figure>

=== "Inverted tunes, sextupoles on"

    <figure markdown>
    ![fitted BPM and corrector gains](../../assets/figures/p23_p13_final_sexts_on/multi/k1-t-g-r/k1-t-g-r_gains.png)
    <figcaption>Fitted gain per corrector (delta cases, mean DVT gain held at 0) and per BPM and plane, where gains were free. Circles and squares: horizontal and vertical BPM gain; one colour per case, as in the key above; error bars are 1 sigma. The rolls are always free in a gains case, otherwise the vertical BPM gains absorb the vertical dispersion.</figcaption>
    </figure>

    <figure markdown>
    ![fitted BPM roll against s](../../assets/figures/p23_p13_final_sexts_on/multi/k1-t-g-r/k1-t-g-r_bpm_rolls.png)
    <figcaption>Fitted roll per BPM, where BPM rolls were free; error bars are 1 sigma.</figcaption>
    </figure>

## Fitted lattice, against the tune-matched model

=== "Inverted tunes, 28th"

    <figure markdown>
    ![beta-beating against the matched model](../../assets/figures/p23_p13_final/multi/k1-t-g-r/k1-t-g-r_beta_beating_matched.png)
    <figcaption>Beta-beating against the tune-matched model, with the measured points; the machine-knob model is the dotted curve.</figcaption>
    </figure>

    <figure markdown>
    ![phase error against the matched model](../../assets/figures/p23_p13_final/multi/k1-t-g-r/k1-t-g-r_phase_error_matched.png)
    <figcaption>Phase error, referred to the lattice matched to the measured tune.</figcaption>
    </figure>

    <figure markdown>
    ![BPM-to-BPM phase advance against the matched model](../../assets/figures/p23_p13_final/multi/k1-t-g-r/k1-t-g-r_phase_advance_matched.png)
    <figcaption>Phase advance between adjacent BPMs, computed from each fitted lattice, the matched model and the measured points.</figcaption>
    </figure>

    <figure markdown>
    ![dispersion against the matched model](../../assets/figures/p23_p13_final/multi/k1-t-g-r/k1-t-g-r_dispersion_matched.png)
    <figcaption>Dispersion, referred to the lattice matched to the measured tune.</figcaption>
    </figure>

    <figure markdown>
    ![coupling against the matched model](../../assets/figures/p23_p13_final/multi/k1-t-g-r/k1-t-g-r_coupling_matched.png)
    <figcaption>Coupling amplitudes, referred to the tune-matched lattice.</figcaption>
    </figure>

=== "Inverted tunes, QDE14 error"

    <figure markdown>
    ![beta-beating against the matched model](../../assets/figures/p23_p13_final_qde14/multi/k1-t-g-r/k1-t-g-r_beta_beating_matched.png)
    <figcaption>Beta-beating against the tune-matched model, with the measured points; the machine-knob model is the dotted curve.</figcaption>
    </figure>

    <figure markdown>
    ![phase error against the matched model](../../assets/figures/p23_p13_final_qde14/multi/k1-t-g-r/k1-t-g-r_phase_error_matched.png)
    <figcaption>Phase error, referred to the lattice matched to the measured tune.</figcaption>
    </figure>

    <figure markdown>
    ![BPM-to-BPM phase advance against the matched model](../../assets/figures/p23_p13_final_qde14/multi/k1-t-g-r/k1-t-g-r_phase_advance_matched.png)
    <figcaption>Phase advance between adjacent BPMs, computed from each fitted lattice, the matched model and the measured points.</figcaption>
    </figure>

    <figure markdown>
    ![dispersion against the matched model](../../assets/figures/p23_p13_final_qde14/multi/k1-t-g-r/k1-t-g-r_dispersion_matched.png)
    <figcaption>Dispersion, referred to the lattice matched to the measured tune.</figcaption>
    </figure>

    <figure markdown>
    ![coupling against the matched model](../../assets/figures/p23_p13_final_qde14/multi/k1-t-g-r/k1-t-g-r_coupling_matched.png)
    <figcaption>Coupling amplitudes, referred to the tune-matched lattice.</figcaption>
    </figure>

=== "Inverted tunes, QDE14+QDE3 error"

    <figure markdown>
    ![beta-beating against the matched model](../../assets/figures/p23_p13_final_qde14_qde3/multi/k1-t-g-r/k1-t-g-r_beta_beating_matched.png)
    <figcaption>Beta-beating against the tune-matched model, with the measured points; the machine-knob model is the dotted curve.</figcaption>
    </figure>

    <figure markdown>
    ![phase error against the matched model](../../assets/figures/p23_p13_final_qde14_qde3/multi/k1-t-g-r/k1-t-g-r_phase_error_matched.png)
    <figcaption>Phase error, referred to the lattice matched to the measured tune.</figcaption>
    </figure>

    <figure markdown>
    ![BPM-to-BPM phase advance against the matched model](../../assets/figures/p23_p13_final_qde14_qde3/multi/k1-t-g-r/k1-t-g-r_phase_advance_matched.png)
    <figcaption>Phase advance between adjacent BPMs, computed from each fitted lattice, the matched model and the measured points.</figcaption>
    </figure>

    <figure markdown>
    ![dispersion against the matched model](../../assets/figures/p23_p13_final_qde14_qde3/multi/k1-t-g-r/k1-t-g-r_dispersion_matched.png)
    <figcaption>Dispersion, referred to the lattice matched to the measured tune.</figcaption>
    </figure>

    <figure markdown>
    ![coupling against the matched model](../../assets/figures/p23_p13_final_qde14_qde3/multi/k1-t-g-r/k1-t-g-r_coupling_matched.png)
    <figcaption>Coupling amplitudes, referred to the tune-matched lattice.</figcaption>
    </figure>

=== "Inverted tunes, sextupoles on"

    <figure markdown>
    ![beta-beating against the matched model](../../assets/figures/p23_p13_final_sexts_on/multi/k1-t-g-r/k1-t-g-r_beta_beating_matched.png)
    <figcaption>Beta-beating against the tune-matched model, with the measured points; the machine-knob model is the dotted curve.</figcaption>
    </figure>

    <figure markdown>
    ![phase error against the matched model](../../assets/figures/p23_p13_final_sexts_on/multi/k1-t-g-r/k1-t-g-r_phase_error_matched.png)
    <figcaption>Phase error, referred to the lattice matched to the measured tune.</figcaption>
    </figure>

    <figure markdown>
    ![BPM-to-BPM phase advance against the matched model](../../assets/figures/p23_p13_final_sexts_on/multi/k1-t-g-r/k1-t-g-r_phase_advance_matched.png)
    <figcaption>Phase advance between adjacent BPMs, computed from each fitted lattice, the matched model and the measured points.</figcaption>
    </figure>

    <figure markdown>
    ![dispersion against the matched model](../../assets/figures/p23_p13_final_sexts_on/multi/k1-t-g-r/k1-t-g-r_dispersion_matched.png)
    <figcaption>Dispersion, referred to the lattice matched to the measured tune.</figcaption>
    </figure>

    <figure markdown>
    ![coupling against the matched model](../../assets/figures/p23_p13_final_sexts_on/multi/k1-t-g-r/k1-t-g-r_coupling_matched.png)
    <figcaption>Coupling amplitudes, referred to the tune-matched lattice.</figcaption>
    </figure>

## Tune and chromaticity

=== "Inverted tunes, 28th"

    <figure markdown>
    ![fitted tune per case](../../assets/figures/p23_p13_final/multi/k1-t-g-r/k1-t-g-r_case_tunes.png)
    <figcaption>Fitted tune per case against the measured tune, bar length is the error.</figcaption>
    </figure>

    <figure markdown>
    ![fitted chromaticity per case](../../assets/figures/p23_p13_final/multi/k1-t-g-r/k1-t-g-r_case_chromaticity.png)
    <figcaption>Fitted Q'H and Q'V against the measurement, under both Dp/p calibrations.</figcaption>
    </figure>

=== "Inverted tunes, QDE14 error"

    <figure markdown>
    ![fitted tune per case](../../assets/figures/p23_p13_final_qde14/multi/k1-t-g-r/k1-t-g-r_case_tunes.png)
    <figcaption>Fitted tune per case against the measured tune, bar length is the error.</figcaption>
    </figure>

    <figure markdown>
    ![fitted chromaticity per case](../../assets/figures/p23_p13_final_qde14/multi/k1-t-g-r/k1-t-g-r_case_chromaticity.png)
    <figcaption>Fitted Q'H and Q'V against the measurement, under both Dp/p calibrations.</figcaption>
    </figure>

=== "Inverted tunes, QDE14+QDE3 error"

    <figure markdown>
    ![fitted tune per case](../../assets/figures/p23_p13_final_qde14_qde3/multi/k1-t-g-r/k1-t-g-r_case_tunes.png)
    <figcaption>Fitted tune per case against the measured tune, bar length is the error.</figcaption>
    </figure>

    <figure markdown>
    ![fitted chromaticity per case](../../assets/figures/p23_p13_final_qde14_qde3/multi/k1-t-g-r/k1-t-g-r_case_chromaticity.png)
    <figcaption>Fitted Q'H and Q'V against the measurement, under both Dp/p calibrations.</figcaption>
    </figure>

=== "Inverted tunes, sextupoles on"

    <figure markdown>
    ![fitted tune per case](../../assets/figures/p23_p13_final_sexts_on/multi/k1-t-g-r/k1-t-g-r_case_tunes.png)
    <figcaption>Fitted tune per case against the measured tune, bar length is the error.</figcaption>
    </figure>

    <figure markdown>
    ![fitted chromaticity per case](../../assets/figures/p23_p13_final_sexts_on/multi/k1-t-g-r/k1-t-g-r_case_chromaticity.png)
    <figcaption>Fitted Q'H and Q'V against the measurement, under both Dp/p calibrations.</figcaption>
    </figure>

## Residuals

=== "Inverted tunes, 28th"

    <figure markdown>
    ![delta-orbit residual per BPM](../../assets/figures/p23_p13_final/multi/k1-t-g-r/k1-t-g-r_residuals_delta.png)
    <figcaption>Delta-orbit residual rms per BPM, measured minus model.</figcaption>
    </figure>

    <figure markdown>
    ![closed-orbit residual per BPM](../../assets/figures/p23_p13_final/multi/k1-t-g-r/k1-t-g-r_residuals_absolute.png)
    <figcaption>Closed-orbit residual rms per BPM, measured minus model.</figcaption>
    </figure>

    <figure markdown>
    ![residual per scored measurement](../../assets/figures/p23_p13_final/multi/k1-t-g-r/k1-t-g-r_scores.png)
    <figcaption>Residual rms per scored measurement, as a percentage of the measured amplitude, log scale.</figcaption>
    </figure>

=== "Inverted tunes, QDE14 error"

    <figure markdown>
    ![delta-orbit residual per BPM](../../assets/figures/p23_p13_final_qde14/multi/k1-t-g-r/k1-t-g-r_residuals_delta.png)
    <figcaption>Delta-orbit residual rms per BPM, measured minus model.</figcaption>
    </figure>

    <figure markdown>
    ![closed-orbit residual per BPM](../../assets/figures/p23_p13_final_qde14/multi/k1-t-g-r/k1-t-g-r_residuals_absolute.png)
    <figcaption>Closed-orbit residual rms per BPM, measured minus model.</figcaption>
    </figure>

    <figure markdown>
    ![residual per scored measurement](../../assets/figures/p23_p13_final_qde14/multi/k1-t-g-r/k1-t-g-r_scores.png)
    <figcaption>Residual rms per scored measurement, as a percentage of the measured amplitude, log scale.</figcaption>
    </figure>

=== "Inverted tunes, QDE14+QDE3 error"

    <figure markdown>
    ![delta-orbit residual per BPM](../../assets/figures/p23_p13_final_qde14_qde3/multi/k1-t-g-r/k1-t-g-r_residuals_delta.png)
    <figcaption>Delta-orbit residual rms per BPM, measured minus model.</figcaption>
    </figure>

    <figure markdown>
    ![closed-orbit residual per BPM](../../assets/figures/p23_p13_final_qde14_qde3/multi/k1-t-g-r/k1-t-g-r_residuals_absolute.png)
    <figcaption>Closed-orbit residual rms per BPM, measured minus model.</figcaption>
    </figure>

    <figure markdown>
    ![residual per scored measurement](../../assets/figures/p23_p13_final_qde14_qde3/multi/k1-t-g-r/k1-t-g-r_scores.png)
    <figcaption>Residual rms per scored measurement, as a percentage of the measured amplitude, log scale.</figcaption>
    </figure>

=== "Inverted tunes, sextupoles on"

    <figure markdown>
    ![delta-orbit residual per BPM](../../assets/figures/p23_p13_final_sexts_on/multi/k1-t-g-r/k1-t-g-r_residuals_delta.png)
    <figcaption>Delta-orbit residual rms per BPM, measured minus model.</figcaption>
    </figure>

    <figure markdown>
    ![closed-orbit residual per BPM](../../assets/figures/p23_p13_final_sexts_on/multi/k1-t-g-r/k1-t-g-r_residuals_absolute.png)
    <figcaption>Closed-orbit residual rms per BPM, measured minus model.</figcaption>
    </figure>

    <figure markdown>
    ![residual per scored measurement](../../assets/figures/p23_p13_final_sexts_on/multi/k1-t-g-r/k1-t-g-r_scores.png)
    <figcaption>Residual rms per scored measurement, as a percentage of the measured amplitude, log scale.</figcaption>
    </figure>
