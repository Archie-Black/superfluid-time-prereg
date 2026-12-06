# Fresh-seed confirmation of T3 (MEASURED, 2026-12-06, run from this staged copy)
Command: `python gpe_echo.py 3300 <v> ../confirm_fresh_seed_3300` for v = 0.20 and 0.70 (seed 3300 was not used in any original run, which used 3000–3007 and 3010–3013). Box, 1 thread each, ~152 s each.

| Quantity | Laminar v=0.20 (seed 3300) | Turbulent v=0.70 (seed 3300) | Original 8-seed means (t3_summary.json) |
|---|---|---|---|
| spectral-entropy change dS (nats) | -0.043114 | +0.610530 | -0.04312 / +0.6105 |
| vortices at T (outside obstacle core) | 0 | 16 | 0 / 16 |
| 1 - F (eps = 1e-6, T = 80) | 4.77e-12 | 9.69e-12 | 4.77e-12 / 9.69e-12 |
| damped-GPE echo F (gamma = 0.01) | 0.96015 | 0.75352 | 0.96015 / 0.75354 |

Result: the fresh seed reproduces the original numbers to the digits shown, **including the pre-registered P2 failure** (turbulent echo still ~1 at T = 80).
Honest reading (REASONED): the seed only sets a 1e-3 noise seed on the initial condition, and the run-to-run standard deviations are tiny (e.g. sd of dS ~ 3e-5), so additional seeds are near-replicates of an almost deterministic flow; they test reproducibility, not statistical independence. The T3b long runs (T up to 400) were *not* re-run (about 9 minutes per run).
