# Handover

Not published on the site. The earlier session log is in git history (`git log -- HANDOVER.md`).

## Open

1. **Gain fits (delta case refit 2026-11-18).** `run()` refuses `fit_gains` without `quad_tilt`; the cases are `k1+t+g` (delta: BPM and corrector gains, mean DVT gain held at 0 via `--zero-mean-gain-pattern DVT.*`) and `k1+b+dy+t+g` (absolute, BPM gains only). The switch follows psb_sim: on synthetic data BPM-only gains left 2.2 % beta-beating and 2.9e-2 phase error, BPM + corrector gains recovered fully. Gain fits report uncertainties for every knob and gain (`gains.csv`). Multi-momentum, rms residuals (`k1+t` -> `k1+t+g`, from `predictions/scoreboard.csv`):
   - Scores apply the fitted BPM gains to every model reading (delta, closed orbit, dispersion; `tests/test_predict_gains.py`). Before 2026-11-18 only delta orbits were scaled, which made the gain fits look worse on dispersion-x and on the static orbit.
   - delta, `p23_p13_final`: delta-y 7.4e-5 -> 1.3e-5, delta-x 5.9e-5 -> 4.6e-5, dispersion-x 0.156 -> 0.064, dispersion-y 0.157 -> 0.137. `p17_p23_final`: delta-y 2.0e-5 -> 8.1e-6, delta-x 6.3e-5 -> 4.3e-5, dispersion-x 0.096 -> 0.104, dispersion-y 0.046 -> 0.047.
   - Adding corrector gains left every delta residual within 2 % of the earlier BPM-only gain fit (2026-10-09).
   - Fitted gains (both campaigns alike): DHZ mean -0.14 / -0.15, rms 0.15 / 0.17 (sigma 0.005); DVT rms 0.03; BPM x mean -0.05 / -0.04, BPM y mean -0.04. Tilts 2.3 / 2.5 mrad rms.
   - absolute (`k1+b+dy+t` -> `+g`), `p23_p13_final`: static-x 7.3e-6 -> 7.0e-6, static-y 8.5e-6 -> 7.5e-6, dispersion-x 0.039 -> 0.0028, dispersion-y 0.020 -> 0.015. `p17_p23_final`: static-x 1.4e-5 -> 1.4e-5, static-y 2.8e-6 -> 2.5e-6, dispersion-x 0.075 -> 0.0037, dispersion-y 0.012 -> 0.0095.
   - With the updated `accelmo` the delta gain fit's tilts are ~2 mrad rms (the pre-update fit gave 17-20 mrad; that blow-up was an artefact). BPM gain splits no longer look pathological: `p23_p13_final` mean vertical BPM gain -0.03.
   - Absolute gain fit: bends and offsets have uncertainties as large as their values (6.6e-4 against 5.1e-4 rad; 7.1e-4 against 1.6e-4 m), so their prior widths (`GAIN_KNOB_SIGMAS` in `scripts/run_campaign_fits.py`, 1e-3 rad and 1e-3 m, chosen about 3x the plain fits' largest value) mostly decide them.
   Not yet done: tighten `--knob-sigma` and check the delta-y gain survives; compare gain fits at matched regularisation with the plain fits (item 4).
1a. **Measured optics come from the `0mm` folder only (2026-11-30).** The reference used to be the folder with the most files; for `p17_p23_final_qde14_qde3` that was `m2mm`, which has almost no horizontal AC-dipole drive: the summed x line is 0.09-0.94 against 15-23 in y over all 26 shots (about 100x weaker, 8-17x its own noise floor). The measured horizontal optics fail: beta from phase is negative at some BPMs, rms beta-beating 170 % and phase-advance error 7 % against 10 % and 0.4 % from the 2026-10-08 run (per-plane rank-2 cleaning; psb_md now cleans [x|y] jointly at rank 4). LOCO fits are unaffected. Whether the rank is the cause was not tested. Dispersion comes from the closed orbits (tmom-recon), so the off-momentum folders have no optics chain.
1b. **Report restructured (2026-11-30).** Absolute-orbit fits and `--absolute-planes` are gone; the report is delta only, one page per fitted option (`k1`, `k1+t`, `k1+t+g`, `k1+t+g+r`). `k1+t+g+r` adds one roll per BPM (`--fit-bpm-roll`, prior `--sigma-bpm-roll` 10 mrad, needs `--fit-gains`); `predict_loco.read_out` scores it through the fitted gain and roll. Not yet fitted: run `scripts/run_campaign_fits.py --cases none__k1+t+g+r__bpm-family` per campaign on dev3, then `refresh_docs.sh`. Old `results/matrix_*/xy__*` directories are unused.
2. **The model's vertical dispersion is wrong.** The machine has 7.7e-5 m rms where the model has 2.0e-5 m; horizontally the residual is 79–84 % of the measured amplitude. Under the global reference this enters every off-momentum target as a 40–90 σ first-order term, and caps the multi-momentum fits. The momentum estimates and the dispersion orbits themselves are ruled out.
3. **`DPP_PER_MM`** is 6e-4; the chroma scan gives 4.5e-4. Unexplained.
4. **The closed-orbit null space is large.** Judge a fit by derived quantities (loss, closed orbit), not by knobs. A fit's own residual is not a quality score. Knob priors are physical widths (`FAMILIES`, `psb_md.error_model`).
5. **Tests (2026-11-18, dev3): all 101 pass**. Fixed by making `pymadng-utils` an editable source and requiring `xtrack>=0.118.6` in the `test` extra (now 0.119.0).

## Traps

- Run fits (`run_campaign_fits`, `predict_loco`, `case_optics`) on `cs-ccr-dev3`, not omc1: six parallel fits crashed omc1 on 2026-10-09. `.logs/dev3_refresh.sh` is the trimmed driver; use `PYTHONPATH=$PWD` and no `pkill -f` over ssh (it matches its own shell).
- Absolute-orbit gain fits fit BPM gains only (`fit_corrector_gains=False`): an absolute plane carries every corrector's standing kick. Families with no default gain-fit width (bends, `dy`) need `--knob-sigma`; `run_campaign_fits` passes them.

- A wrong `pt` biases the fit, and a sign error makes the lattice unstable (MAD's normal form fails). `test_pt_mode.py` uses 20 % low.
- Analysis scripts must build the model as the driver does (`build_model`, tune and corrector knobs). `open_interface` applies neither.
- Fixtures speak the machine's convention (LSA `/K`); convert to MAD's at the driver's boundary.
- A `|` inside inline maths silently kills a Markdown table. Write `$\lvert v\rvert$`; `tests/test_report_render.py` checks.
- `pymadng` waits with `select()`, which rejects descriptors ≥ 1024: about 250 workers. `ClosedOrbitFitter` caps at `machine_worker_limit()` and gives each process several settings.

## Rules

- The acquisition mount is read-only; generated output stays here.
- No mocks or monkeypatching in tests; prefer physics checks to pinning implementation.
- Delete focused debug scripts once the diagnosis is done.
- Upstream (`psb_md`, `tmom_recon`, `xtrack_tools`, `pymadng`) is imported, not edited. `accelmo` is edited only for features this repo needs (2026-10-08: `kick_prefix` and attribute-keyed `knob_sigmas` in `CalibratedClosedOrbitFitter`).
