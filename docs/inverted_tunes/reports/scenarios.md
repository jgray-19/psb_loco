# Scenario comparison, scenario comparison

PSB ring 3 · Inverted tunes, 28th as the unperturbed baseline, against Inverted tunes, QDE14 error, Inverted tunes, QDE14+QDE3 error, Inverted tunes, sextupoles on. The left column of each perturbation figure is measurement against measurement; the right is the same difference taken between the LOCO-fitted lattices.

## Tune and chromaticity

<figure markdown>
![measured tune and chromaticity per scenario](../../assets/figures/scenarios/inverted/scenario_tunes_chromas.png)
<figcaption>Measured tune and Q'H / Q'V, one group of bars per scenario.</figcaption>
</figure>

<figure markdown>
![tune and chromaticity shift per scenario](../../assets/figures/scenarios/inverted/scenario_perturbation_tunes.png)
<figcaption>Measured tune and chromaticity, each scenario minus the unperturbed baseline.</figcaption>
</figure>

## Effect of the perturbations

=== "Fitted with gradients only"

    **Left:** measured, from each scenario's AC-dipole turn-by-turn, minus the baseline's value at the same BPM. Bars are omc3's error and the kick bootstrap, added in quadrature for the two scenarios.  
    **Right:** optics at the BPMs of the lattice fitted with gradients only (`none__k1__bpm-family`) to each scenario, minus the baseline's fitted lattice. Bars are the left column's measured bars; the fit has none of its own.  
    **Amplitude beta:** left is beta from the BPM amplitudes as measured, not corrected by any gain. Right is the lattice beta, the same curves as the phase figure.

    <figure markdown>
    ![beta-beating difference from baseline](../../assets/figures/scenarios/inverted/gradients/scenario_perturbation_beta.png)
    <figcaption>Relative beta-beating from the measured phase, each scenario minus the unperturbed baseline at the same BPM.</figcaption>
    </figure>

    <figure markdown>
    ![amplitude beta difference from baseline](../../assets/figures/scenarios/inverted/gradients/scenario_perturbation_beta_amp.png)
    <figcaption>The same quantity from the measured amplitude, which needs the BPM gains.</figcaption>
    </figure>

    <figure markdown>
    ![phase advance difference from baseline](../../assets/figures/scenarios/inverted/gradients/scenario_perturbation_phase.png)
    <figcaption>Phase advance, BPM to BPM, each scenario minus the baseline.</figcaption>
    </figure>

    <figure markdown>
    ![dispersion difference from baseline](../../assets/figures/scenarios/inverted/gradients/scenario_perturbation_dispersion.png)
    <figcaption>Dispersion, each scenario minus the baseline, in metres.</figcaption>
    </figure>

    <figure markdown>
    ![coupling difference from baseline](../../assets/figures/scenarios/inverted/gradients/scenario_perturbation_coupling.png)
    <figcaption>Coupling RDT amplitudes, each scenario minus the baseline.</figcaption>
    </figure>

=== "Fitted with gradients and rolls"

    **Left:** measured, from each scenario's AC-dipole turn-by-turn, minus the baseline's value at the same BPM. Bars are omc3's error and the kick bootstrap, added in quadrature for the two scenarios.  
    **Right:** optics at the BPMs of the lattice fitted with gradients and rolls (`none__k1+t__bpm-family`) to each scenario, minus the baseline's fitted lattice. Bars are the left column's measured bars; the fit has none of its own.  
    **Amplitude beta:** left is beta from the BPM amplitudes as measured, not corrected by any gain. Right is the lattice beta, the same curves as the phase figure.

    <figure markdown>
    ![beta-beating difference from baseline](../../assets/figures/scenarios/inverted/rolls/scenario_perturbation_beta.png)
    <figcaption>Relative beta-beating from the measured phase, each scenario minus the unperturbed baseline at the same BPM.</figcaption>
    </figure>

    <figure markdown>
    ![amplitude beta difference from baseline](../../assets/figures/scenarios/inverted/rolls/scenario_perturbation_beta_amp.png)
    <figcaption>The same quantity from the measured amplitude, which needs the BPM gains.</figcaption>
    </figure>

    <figure markdown>
    ![phase advance difference from baseline](../../assets/figures/scenarios/inverted/rolls/scenario_perturbation_phase.png)
    <figcaption>Phase advance, BPM to BPM, each scenario minus the baseline.</figcaption>
    </figure>

    <figure markdown>
    ![dispersion difference from baseline](../../assets/figures/scenarios/inverted/rolls/scenario_perturbation_dispersion.png)
    <figcaption>Dispersion, each scenario minus the baseline, in metres.</figcaption>
    </figure>

    <figure markdown>
    ![coupling difference from baseline](../../assets/figures/scenarios/inverted/rolls/scenario_perturbation_coupling.png)
    <figcaption>Coupling RDT amplitudes, each scenario minus the baseline.</figcaption>
    </figure>

=== "Fitted with gradients, rolls, BPM and corrector gains"

    **Left:** measured, from each scenario's AC-dipole turn-by-turn, minus the baseline's value at the same BPM. Bars are omc3's error and the kick bootstrap, added in quadrature for the two scenarios.  
    **Right:** optics at the BPMs of the lattice fitted with gradients, rolls, BPM and corrector gains (`none__k1+t+g__bpm-family`) to each scenario, minus the baseline's fitted lattice. Bars are the left column's measured bars; the fit has none of its own.  
    **Amplitude beta:** left is rerun through harpy and omc3 with this fit's BPM gains divided out of the turn-by-turn data, one rerun per campaign, baseline included, with that campaign's own fitted gains. Right is the lattice beta, the same curves as the phase figure.

    <figure markdown>
    ![beta-beating difference from baseline](../../assets/figures/scenarios/inverted/gains/scenario_perturbation_beta.png)
    <figcaption>Relative beta-beating from the measured phase, each scenario minus the unperturbed baseline at the same BPM.</figcaption>
    </figure>

    <figure markdown>
    ![amplitude beta difference from baseline](../../assets/figures/scenarios/inverted/gains/scenario_perturbation_beta_amp.png)
    <figcaption>The same quantity from the measured amplitude, which needs the BPM gains.</figcaption>
    </figure>

    <figure markdown>
    ![phase advance difference from baseline](../../assets/figures/scenarios/inverted/gains/scenario_perturbation_phase.png)
    <figcaption>Phase advance, BPM to BPM, each scenario minus the baseline.</figcaption>
    </figure>

    <figure markdown>
    ![dispersion difference from baseline](../../assets/figures/scenarios/inverted/gains/scenario_perturbation_dispersion.png)
    <figcaption>Dispersion, each scenario minus the baseline, in metres.</figcaption>
    </figure>

    <figure markdown>
    ![coupling difference from baseline](../../assets/figures/scenarios/inverted/gains/scenario_perturbation_coupling.png)
    <figcaption>Coupling RDT amplitudes, each scenario minus the baseline.</figcaption>
    </figure>

=== "Fitted with gradients, rolls, BPM and corrector gains and BPM rolls"

    **Left:** measured, from each scenario's AC-dipole turn-by-turn, minus the baseline's value at the same BPM. Bars are omc3's error and the kick bootstrap, added in quadrature for the two scenarios.  
    **Right:** optics at the BPMs of the lattice fitted with gradients, rolls, BPM and corrector gains and BPM rolls (`none__k1+t+g+r__bpm-family`) to each scenario, minus the baseline's fitted lattice. Bars are the left column's measured bars; the fit has none of its own.  
    **Amplitude beta:** left is rerun through harpy and omc3 with this fit's BPM gains divided out of the turn-by-turn data, one rerun per campaign, baseline included, with that campaign's own fitted gains. Right is the lattice beta, the same curves as the phase figure.

    <figure markdown>
    ![beta-beating difference from baseline](../../assets/figures/scenarios/inverted/bpm-rolls/scenario_perturbation_beta.png)
    <figcaption>Relative beta-beating from the measured phase, each scenario minus the unperturbed baseline at the same BPM.</figcaption>
    </figure>

    <figure markdown>
    ![amplitude beta difference from baseline](../../assets/figures/scenarios/inverted/bpm-rolls/scenario_perturbation_beta_amp.png)
    <figcaption>The same quantity from the measured amplitude, which needs the BPM gains.</figcaption>
    </figure>

    <figure markdown>
    ![phase advance difference from baseline](../../assets/figures/scenarios/inverted/bpm-rolls/scenario_perturbation_phase.png)
    <figcaption>Phase advance, BPM to BPM, each scenario minus the baseline.</figcaption>
    </figure>

    <figure markdown>
    ![dispersion difference from baseline](../../assets/figures/scenarios/inverted/bpm-rolls/scenario_perturbation_dispersion.png)
    <figcaption>Dispersion, each scenario minus the baseline, in metres.</figcaption>
    </figure>

    <figure markdown>
    ![coupling difference from baseline](../../assets/figures/scenarios/inverted/bpm-rolls/scenario_perturbation_coupling.png)
    <figcaption>Coupling RDT amplitudes, each scenario minus the baseline.</figcaption>
    </figure>

## Fitted gradients against the baseline

=== "Multi momentum, gradients"

    <figure markdown>
    ![fitted gradient difference from baseline](../../assets/figures/scenarios/inverted/scenario-comparison/multi/none__k1__bpm-family/knob_diffs_dk1l.png)
    <figcaption>Fitted gradient per magnet, each scenario minus the unperturbed baseline.</figcaption>
    </figure>

=== "Multi momentum, gradients and rolls"

    <figure markdown>
    ![fitted gradient difference from baseline](../../assets/figures/scenarios/inverted/scenario-comparison/multi/none__k1+t__bpm-family/knob_diffs_dk1l.png)
    <figcaption>Fitted gradient per magnet, each scenario minus the unperturbed baseline.</figcaption>
    </figure>

    <figure markdown>
    ![fitted roll difference from baseline](../../assets/figures/scenarios/inverted/scenario-comparison/multi/none__k1+t__bpm-family/knob_diffs_tilt.png)
    <figcaption>Fitted roll per magnet, each scenario minus the unperturbed baseline.</figcaption>
    </figure>

=== "Multi momentum, gradients, rolls and BPM and corrector gains"

    <figure markdown>
    ![fitted gradient difference from baseline](../../assets/figures/scenarios/inverted/scenario-comparison/multi/none__k1+t+g__bpm-family/knob_diffs_dk1l.png)
    <figcaption>Fitted gradient per magnet, each scenario minus the unperturbed baseline.</figcaption>
    </figure>

    <figure markdown>
    ![fitted roll difference from baseline](../../assets/figures/scenarios/inverted/scenario-comparison/multi/none__k1+t+g__bpm-family/knob_diffs_tilt.png)
    <figcaption>Fitted roll per magnet, each scenario minus the unperturbed baseline.</figcaption>
    </figure>

=== "Multi momentum, gradients, rolls, BPM and corrector gains and BPM rolls"

    <figure markdown>
    ![fitted gradient difference from baseline](../../assets/figures/scenarios/inverted/scenario-comparison/multi/none__k1+t+g+r__bpm-family/knob_diffs_dk1l.png)
    <figcaption>Fitted gradient per magnet, each scenario minus the unperturbed baseline.</figcaption>
    </figure>

    <figure markdown>
    ![fitted roll difference from baseline](../../assets/figures/scenarios/inverted/scenario-comparison/multi/none__k1+t+g+r__bpm-family/knob_diffs_tilt.png)
    <figcaption>Fitted roll per magnet, each scenario minus the unperturbed baseline.</figcaption>
    </figure>
