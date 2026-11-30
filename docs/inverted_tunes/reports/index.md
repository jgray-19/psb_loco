# Results

Every fit on this working point. 4 machine configurations, shown as tabs on each page: Inverted tunes, 28th, Inverted tunes, QDE14 error, Inverted tunes, QDE14+QDE3 error, Inverted tunes, sextupoles on. $\chi^2$ is the fit's objective: the inverse-variance weighted residuals plus the Gaussian priors.

## Multi momentum

| fitted option | configuration | $\chi^2$ | residuals | parameters | $\chi^2$ / residual | $\chi^2$ / (residuals $-$ parameters) | iterations | stopped |
|---|---|---|---|---|---|---|---|---|
| [Gradients, lumped to 32 knobs by cell](k1.md) | Inverted tunes, 28th | 7.747e+05 | 4672 | 48 | 165.8 | 167.5 | 12 | loss_converged |
| [Gradients, lumped to 32 knobs by cell](k1.md) | Inverted tunes, QDE14 error | 6.584e+05 | 4672 | 48 | 140.9 | 142.4 | 12 | loss_converged |
| [Gradients, lumped to 32 knobs by cell](k1.md) | Inverted tunes, QDE14+QDE3 error | 8.322e+05 | 4672 | 48 | 178.1 | 180 | 11 | loss_converged |
| [Gradients, lumped to 32 knobs by cell](k1.md) | Inverted tunes, sextupoles on | 1.171e+06 | 4672 | 48 | 250.6 | 253.2 | 12 | loss_converged |
| [Gradients and rolls, lumped to 32 knobs by cell](k1-t.md) | Inverted tunes, 28th | 5.297e+04 | 4672 | 96 | 11.34 | 11.57 | 37 | damping_exhausted |
| [Gradients and rolls, lumped to 32 knobs by cell](k1-t.md) | Inverted tunes, QDE14 error | 4.75e+04 | 4672 | 96 | 10.17 | 10.38 | 18 | loss_converged |
| [Gradients and rolls, lumped to 32 knobs by cell](k1-t.md) | Inverted tunes, QDE14+QDE3 error | 5.957e+04 | 4672 | 96 | 12.75 | 13.02 | 18 | loss_converged |
| [Gradients and rolls, lumped to 32 knobs by cell](k1-t.md) | Inverted tunes, sextupoles on | 6.95e+04 | 4672 | 96 | 14.88 | 15.19 | 20 | loss_converged |
| [Gradients, rolls and BPM and corrector gains, lumped to 32 knobs by cell](k1-t-g.md) | Inverted tunes, 28th | 2.19e+04 | 4672 | 140 | 4.688 | 4.833 | 20 | loss_converged |
| [Gradients, rolls and BPM and corrector gains, lumped to 32 knobs by cell](k1-t-g.md) | Inverted tunes, QDE14 error | 1.824e+04 | 4672 | 140 | 3.905 | 4.026 | 19 | loss_converged |
| [Gradients, rolls and BPM and corrector gains, lumped to 32 knobs by cell](k1-t-g.md) | Inverted tunes, QDE14+QDE3 error | 2.953e+04 | 4672 | 140 | 6.321 | 6.516 | 23 | loss_converged |
| [Gradients, rolls and BPM and corrector gains, lumped to 32 knobs by cell](k1-t-g.md) | Inverted tunes, sextupoles on | 3.078e+04 | 4672 | 140 | 6.588 | 6.791 | 21 | loss_converged |
| [Gradients, rolls, BPM and corrector gains and BPM rolls, lumped to 32 knobs by cell](k1-t-g-r.md) | Inverted tunes, 28th | 1.964e+04 | 4672 | 156 | 4.203 | 4.348 | 21 | loss_converged |
| [Gradients, rolls, BPM and corrector gains and BPM rolls, lumped to 32 knobs by cell](k1-t-g-r.md) | Inverted tunes, QDE14 error | 1.688e+04 | 4672 | 156 | 3.612 | 3.737 | 25 | damping_exhausted |
| [Gradients, rolls, BPM and corrector gains and BPM rolls, lumped to 32 knobs by cell](k1-t-g-r.md) | Inverted tunes, QDE14+QDE3 error | 2.771e+04 | 4672 | 156 | 5.931 | 6.135 | 21 | loss_converged |
| [Gradients, rolls, BPM and corrector gains and BPM rolls, lumped to 32 knobs by cell](k1-t-g-r.md) | Inverted tunes, sextupoles on | 2.696e+04 | 4672 | 156 | 5.771 | 5.97 | 21 | loss_converged |
