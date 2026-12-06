# T4 — Self-rendering / analog computer: gain-dissipative condensate network solves XY & Ising (MEASURED + CITED)
Code: xy_solver.py → t4_raw.json → analyze.py → t4_summary.json; extra checks t4_extra_checks.txt.
Model (CITED: Berloff et al., Nat. Mater. 16, 1120 (2017); Kalinin & Berloff, Sci. Rep. 8, 17791 (2018)): each graph node is a condensate ψ_i with gain γ_i; nodes couple through J_ij; gain feedback dγ_i/dt = 0.1(1 − |ψ_i|²) equalises occupations, so at threshold the phases settle into the minimum of H_XY = −Σ J_ij cos(θ_i − θ_j). Ising arm: resonant 2:1 term h ψ_i* (ramped to 1) pins phases to {0, π}. The answer is read directly off the condensate's phase field — the medium "renders" the solution (REASONED tie to the owner's self-rendering-screen idea).

## Pre-registered result: PASS (MEASURED)
| Arm | n | median E/E_opt (best of 5) | success best-of-5 (Wilson 95%) | success single run (Wilson 95%) |
|---|---|---|---|---|
| XY, N=8, Gaussian J, U=0 | 40 | 1.000000 (min 0.9999999987) | 100% [91.2, 100] | 99.5% [97.2, 99.9] |
| XY, U=0.5 (polariton self-interaction) | 40 | 1.000000 (min 0.9835) | 97.5% [87.1, 99.6] | 97.5% [94.3, 98.9] |
| Ising, N=14, J=±1, exact 2^14 brute force | 40 | 1.000 | 100% [91.2, 100] exact ground state | 82.0% [76.1, 86.7] |
| Baseline: random phases | 40 | XY 0.003, Ising −0.003 | — | — |
| Baseline: single L-BFGS gradient descent (XY) | 40 | 0.99999999999 | 100% | 96.5% [93.0, 98.3] |
Thresholds (median ≥ 0.99, success ≥ 70%) met in both arms.

## Reference validity (MEASURED)
- XY reference = best of 2000 multistart L-BFGS. Cross-checked vs 72-angle grid brute force on three N=5 graphs: difference 0.0 (all three had collinear optima). Added non-collinear check (antiferro triangle, 120° optimum): multistart = grid = exact −2.6 to 1e−15; analog solver also −2.6.
- 31 / 40 XY test instances have genuinely non-collinear optima (so the XY arm is not secretly Ising).
- Post-hoc stress (NOT pre-registered, reported as such): 20 dense frustrated N=12 graphs — analog best-of-5 success 100%, single gradient descent 85%.

## Honest reading (REASONED)
- Qualitatively reproduces Berloff 2017: a dissipative condensate network relaxes to the XY ground state with ≥97% single-shot success on small graphs; Ising via 2:1 pumping finds exact ground states (82% single shot, 100% best-of-5).
- No speed-up claim: at N ≤ 14 a classical multistart solves these trivially; the analog advantage, if any, is a hardware-scaling question (UNKNOWN at this size). Simulation time measured: whole T4 batch 77 s wall on the box.
- Single-shot analog (99.5%) slightly beat single-shot gradient descent (96.5%) on XY — consistent with the gain-ramp acting like an annealing schedule (REASONED), but CIs overlap; not a significant claim.
