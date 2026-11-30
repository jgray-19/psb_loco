# Results

Every fit on this working point. 4 machine configurations, shown as tabs on each page: Normal tunes, 29th, Normal tunes, QDE14 error, Normal tunes, QDE14+QDE3 error, Normal tunes, sextupoles on. $\chi^2$ is the fit's objective: the inverse-variance weighted residuals plus the Gaussian priors.

## Multi momentum

| fitted option | configuration | $\chi^2$ | residuals | parameters | $\chi^2$ / residual | $\chi^2$ / (residuals $-$ parameters) | iterations | stopped |
|---|---|---|---|---|---|---|---|---|
| [Gradients, lumped to 32 knobs by cell](k1.md) | Normal tunes, 29th | 1.025e+06 | 4672 | 48 | 219.4 | 221.7 | 10 | loss_converged |
| [Gradients, lumped to 32 knobs by cell](k1.md) | Normal tunes, QDE14 error | 1.026e+06 | 4672 | 48 | 219.5 | 221.8 | 8 | loss_converged |
| [Gradients, lumped to 32 knobs by cell](k1.md) | Normal tunes, QDE14+QDE3 error | 9.118e+05 | 4672 | 48 | 195.2 | 197.2 | 8 | loss_converged |
| [Gradients, lumped to 32 knobs by cell](k1.md) | Normal tunes, sextupoles on | 9.499e+05 | 4672 | 48 | 203.3 | 205.4 | 10 | loss_converged |
| [Gradients and rolls, lumped to 32 knobs by cell](k1-t.md) | Normal tunes, 29th | 9.051e+04 | 4672 | 96 | 19.37 | 19.78 | 19 | loss_converged |
| [Gradients and rolls, lumped to 32 knobs by cell](k1-t.md) | Normal tunes, QDE14 error | 6.364e+04 | 4672 | 96 | 13.62 | 13.91 | 18 | loss_converged |
| [Gradients and rolls, lumped to 32 knobs by cell](k1-t.md) | Normal tunes, QDE14+QDE3 error | 6.292e+04 | 4672 | 96 | 13.47 | 13.75 | 19 | loss_converged |
| [Gradients and rolls, lumped to 32 knobs by cell](k1-t.md) | Normal tunes, sextupoles on | 9.599e+04 | 4672 | 96 | 20.55 | 20.98 | 19 | loss_converged |
| [Gradients, rolls and BPM and corrector gains, lumped to 32 knobs by cell](k1-t-g.md) | Normal tunes, 29th | 3.049e+04 | 4672 | 140 | 6.526 | 6.727 | 28 | damping_exhausted |
| [Gradients, rolls and BPM and corrector gains, lumped to 32 knobs by cell](k1-t-g.md) | Normal tunes, QDE14 error | 2.468e+04 | 4672 | 140 | 5.282 | 5.445 | 23 | loss_converged |
| [Gradients, rolls and BPM and corrector gains, lumped to 32 knobs by cell](k1-t-g.md) | Normal tunes, QDE14+QDE3 error | 2.435e+04 | 4672 | 140 | 5.212 | 5.373 | 27 | damping_exhausted |
| [Gradients, rolls and BPM and corrector gains, lumped to 32 knobs by cell](k1-t-g.md) | Normal tunes, sextupoles on | 2.896e+04 | 4672 | 140 | 6.198 | 6.39 | 24 | loss_converged |
| [Gradients, rolls, BPM and corrector gains and BPM rolls, lumped to 32 knobs by cell](k1-t-g-r.md) | Normal tunes, 29th | 2.491e+04 | 4672 | 156 | 5.331 | 5.516 | 24 | loss_converged |
| [Gradients, rolls, BPM and corrector gains and BPM rolls, lumped to 32 knobs by cell](k1-t-g-r.md) | Normal tunes, QDE14 error | 1.846e+04 | 4672 | 156 | 3.951 | 4.087 | 32 | loss_converged |
| [Gradients, rolls, BPM and corrector gains and BPM rolls, lumped to 32 knobs by cell](k1-t-g-r.md) | Normal tunes, QDE14+QDE3 error | 1.914e+04 | 4672 | 156 | 4.096 | 4.238 | 29 | loss_converged |
| [Gradients, rolls, BPM and corrector gains and BPM rolls, lumped to 32 knobs by cell](k1-t-g-r.md) | Normal tunes, sextupoles on | 2.353e+04 | 4672 | 156 | 5.037 | 5.211 | 14 | loss_converged |
