# T3 — Arrow-of-time split (MEASURED; 2D GPE on the box)
Code: gpe_echo.py (T3), gpe_echo_long.py (T3b); summaries t3_summary.json, t3b_summary.json; raw runs/ and runs_long/.
Setup: 2D GPE, ħ=m=1, gn₀=1 (c=1, ξ=1), 256² periodic grid, L=128ξ, Strang split-step dt=0.02 (time-reversible to round-off: ε=0 echo gives F = 1 − O(1e−15) in both arms, MEASURED). Gaussian obstacle (4μ, width 3ξ) dragged at 0.20c (laminar arm) or 0.70c (turbulent arm). Time reversal = complex conjugation + reversed obstacle path; Loschmidt perturbation g → g(1+ε).

## T3 as pre-registered (T=80, seeds 3000-3007 ×2 arms): PRIMARY FAIL (P2)
| Metric | Laminar 0.20c | Turbulent 0.70c | Prereg | Result |
|---|---|---|---|---|
| Echo F (ε=1e−6) | 1 − 4.77e−12 | 1 − 9.69e−12 | P1 F_lam ≥ 0.99; P2 F_turb ≤ 0.5 | P1 PASS, **P2 FAIL** |
| Echo 1−F (ε=1e−4) | 4.77e−8 | 9.68e−8 | — | scales exactly as ε² both arms (perturbative regime, no chaos yet) |
| Coarse-grained spectral entropy ΔS (ramp→T), nats | −0.0431 ± 0.00003 (95% CI [−0.04314, −0.04310]) | +0.6105 ± 0.00005 ([0.61043, 0.61049]) | P3 | PASS (ΔS_lam ≤ 0 branch) |
| Vortices at T (outside obstacle core) | 0 | 16 (all 8 seeds) | P4 lam<1, turb≥4 | PASS |
| Damped GPE (γ=0.01 normal component) echo F, ε=0 | 0.96015 ± 0.000004 | 0.75354 ± 0.00004 | secondary | arrow from normal component in both, 6× larger loss in turbulent arm |
Reading: at T=80 the vortex-rich flow already carries a large coarse-grained arrow (ΔS +0.61 vs −0.04 nats) and a much stronger finite-T dissipation, but the microscopic echo was still reversible — the chaos hadn't had time to amplify the perturbation. Seed-to-seed spread is tiny because the 1e−3 seed noise is small relative to the deterministic obstacle forcing (honest caveat: the 8 seeds are near-replicates, so CIs reflect seed noise, not protocol variation).

## T3b addendum (pre-registered after T3, hash 0915296c…, before running): PASS
Horizons 100-400, seeds 3010-3013 ×2 arms, plus twin-trajectory divergence (δψ₀ = 1e−8).
| Metric | Laminar | Turbulent |
|---|---|---|
| Lyapunov λ (fit t∈[100,400], units c/ξ) | 0.0014 [0.0005, 0.0028] | 0.0507 [0.0457, 0.0578] (≈36× laminar) |
| Divergence D(400) from 1e−8 | 2.9e−8 (stays at noise floor) | 0.142 (grew ×5e6) |
| Echo F(ε=1e−6) T=100 / 200 / 300 / 400 | 1−7.3e−12 / 1−3.0e−11 / 1−6.5e−11 / 1−1.1e−10 (∝T², perturbative) | 1−1.7e−11 / 1−1.2e−6 / 0.870 [0.708, 0.973] / **0.246 [0.057, 0.434]** |
| (1−F_turb)/(1−F_lam) at T=400 | — | 6.6×10⁹ (prereg ≥100: PASS) |
Original P2 condition (F_turb ≤ 0.5) is met at T=400 (report-only in T3b).
Caveat: at 0.70c over T=400 the obstacle laps the periodic box ~2×, stirring its own wake (a stirred-box turbulence, not open-flow shedding).

## What this says about the author's arrow-of-time claim (REASONED on MEASURED)
- The underlying flow equation is exactly reversible in both regimes (ε=0 echo exact to 1e−15) — confirms "the flow itself has no arrow".
- Laminar sub-critical flow stays reversible under perturbation for all horizons tested (λ ≈ 0, 1−F ∝ T²).
- Vortex-rich flow develops an arrow three ways: coarse-grained entropy growth (+0.61 nats), exponential sensitivity (λ ≈ 0.05 c/ξ ⇒ echo collapses to 0.25 by T=400), and a normal-component dissipation loss 6× the laminar one. So "the arrow lives in what rides on the medium (vortices + normal fluid + coarse-graining)" is supported in this model. Not a statement about the real vacuum (HYPOTHESIS).
