# Superfluid-medium picture of time: pre-registered numerical checks

A small, fully reproducible program that tests a *picture*: space is a frictionless medium; "time rate" is the local
flow speed of that medium; gravity is its inflow; the arrow of time rides on defects (vortices) and the normal component,
not on the flow itself. Four tests were **pre-registered and hashed before each run** (`prereg/`). Everything is labeled
**DERIVED / MEASURED / CITED / REASONED / HYPOTHESIS / UNKNOWN**. Nothing here is a claim that the picture is true;
it is a record of what a simple version of it does and does not do.

## What was found (and what it is NOT)
| Test | Pre-registered criterion | Outcome | Label |
|---|---|---|---|
| T1 clock rate from flow speed -> redshift | first-order residual vs GR weak-field = 0 | **PASS**: residual 0 at first order, and 0 at all orders vs Schwarzschild exterior | DERIVED + 50-digit numeric check |
| T2 three fingerprints (Landau velocity, quantized circulation, roton/Bogoliubov dispersion) | all citations verify; bound or UNKNOWN | Delivered: Landau-velocity deficit 1 - v_L/c < 1.8e-22; Bogoliubov scale mc^2 > 6.1e15 GeV; quantized circulation UNCONSTRAINED; none excluded | CITED + REASONED (32/32 DOIs Crossref-verified; 2 numbers from memory flagged) |
| T3 arrow of time, 2D GPE, T = 80 (8 seeds/arm) | P1-P4 all | **FAIL on P2** (turbulent echo still 1 - 9.7e-12) | MEASURED |
| T3b addendum, T up to 400 (4 seeds/arm) | Lyapunov > 0 and >= 10x laminar; (1-F) ratio >= 100 | **PASS**: lambda 0.0507 vs 0.0014; echo-loss ratio 6.6e9 | MEASURED |
| T4 analog condensate solver, XY (N=8) and Ising (N=14), 40 instances each | median >= 0.99, success >= 70% | **PASS**: best-of-5 100% XY and Ising ground states vs brute force | MEASURED + CITED (Berloff 2017) |

**Read these limits first.**
1. **T1 is not new mathematics.** That the Painlevé–Gullstrand ("river") metric is Schwarzschild in free-fall coordinates is
   known (Hamilton & Lisle 2008, cited). The contribution is the explicit list of what the picture *requires*: inflow v ~ r^(-1/2)
   (medium compressed toward matter or absorbed by it; an incompressible sink gives the wrong law and fails the control),
   and clocks that see only the effective metric. Only the static spherical sector is tested; frame dragging and
   gravitational waves are **not** derived.
2. **The T3b addendum was written after the T3 primary failure** (it is hashed and was registered before its own runs, but it is a
   post-hoc follow-up). The T3 failure stands as recorded.
3. **T3/T3b are 2D, small, and few-seed**; they test reversibility vs chaos in a Gross–Pitaevskii flow, not gravity.
4. **T4 makes no speed-up claim** (N <= 14 is trivial for a classical multistart).
5. The theory itself is **not** confirmed or refuted by any of this.

## Reproduce
```
pip install -r requirements.txt
(cd t1_derivation   && python derive.py)        # seconds; regenerates t1_results.json (identical to the shipped file)
(cd t2_fingerprints && python t2_numbers.py)    # seconds; regenerates t2_numbers.json
(cd t3_arrow        && python analyze.py && python analyze_long.py)   # re-derives T3/T3b summaries from the raw per-seed runs
(cd t4_xy           && python xy_solver.py && python analyze.py)      # ~80 s; regenerates raw + summary
# re-run the physics from scratch (about 2-9 min per run, 1 thread each):
(cd t3_arrow && python gpe_echo.py <seed> <v> <outdir>)          # T3, seeds >= 3000, v in {0.20, 0.70}
(cd t3_arrow && python gpe_echo_long.py <seed> <v> <outdir>)     # T3b
```
Verified on the author's machine (2026-12-06): derive.py, t2_numbers.py, the T3 analysis and the T4 solver + analysis regenerate the shipped JSON identically (compared as parsed JSON; `t4_raw.json` differs only in its wall-clock `wall_s` field). The original T3b summary script was not retained; `analyze_long.py` is a faithful rewrite from the raw run files that reproduces every T3b value it computes to the last digit (Lyapunov means and their bootstrap CIs, echo means at each horizon, the 6.6e9 ratio and the verdict) — see `t3_arrow/t3b_summary_rederived.json` vs `t3b_summary.json`. It does not recompute the per-horizon echo CIs or the divergence means that appear only in the original summary.
A fresh-seed (3300, not used in any original run) T3 confirmation is in `confirm_fresh_seed_3300/` (see `docs/FRESH_SEED_CONFIRMATION.md`): it reproduces the T3 numbers, **including the pre-registered P2 failure**. The T3b long runs were not re-run with a fresh seed.

## Layout
`prereg/` (hashes) · `t1_derivation/` · `t2_fingerprints/` · `t3_arrow/` (code, raw per-seed runs, summaries) · `t4_xy/` · `citations/` · `paper/` (preprint: paper.md, paper.tex, refs.bib) · `SHA256SUMS`.
Pre-registration hashes: PREREG.md `2306d5d558dde5ca67e13eabe7ed904b3199b5f1502fb6126ceba673fa6b604d`; PREREG_T3b.md — see `prereg/PREREG_T3b.sha256`.

## License
Creative Commons Attribution 4.0 International (CC BY 4.0), Copyright (c) 2026 John DeltakingZero Robitaille. See `LICENSE`, `NOTICE`.
