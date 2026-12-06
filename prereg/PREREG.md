# BECO-98 PRE-REGISTRATION — Superfluid vacuum vs time-fluid spacetime
Registered 2026-12-06 ~07:40 ET (America/Toronto), BEFORE any test code is run. SHA256 of this file is recorded in prereg/PREREG.sha256 and the lane LOG.
Theory under test (owner, Dark Horse): superfluid = MEDIUM; time = FLOW rate of the medium; gravity = inflow; matter = sinks/defects; arrow of time from what rides on the flow (vortices, normal component, coarse-graining), not from the flow.
Seeds: 3000+ only. Compute: box, light only. Labels: MEASURED/DERIVED/PROVEN/CITED/REASONED/HYPOTHESIS/UNKNOWN.

## T1 — Flow speed sets clock rate; redshift from matter density -> inflow -> buoyancy depth (DERIVED, symbolic + numeric check)
H1: In the acoustic/river (Gullstrand–Painlevé) metric ds^2 = -c^2 dt^2 + (dr - v dt)^2, a static clock ticks at dtau/dt = sqrt(1 - v^2/c^2); with the "buoyancy" (Bernoulli) inflow v^2 = -2Phi and Poisson's equation for Phi sourced by matter density, the weak-field redshift equals GR's dnu/nu = dPhi/c^2.
Metric: symbolic residual R = (model clock factor) - (GR clock factor); series in x = GM/(r c^2); numeric residual at Earth surface, GPS orbit, Sun surface, white dwarf, neutron star.
PASS: first-order (weak-field) residual is exactly 0 symbolically (sympy simplify == 0) for exterior vacuum; any nonzero residual is reported with its leading order and regime.
FAIL: nonzero first-order residual.
Secondary pre-registered checks (reported either way): (a) exterior exactness vs full Schwarzschild; (b) interior uniform-density sphere vs interior Schwarzschild (expected residual O(x^2), reported); (c) incompressible-sink inflow v ∝ 1/r^2 must FAIL the 1/r redshift law (null-model control; PASS of control = it is falsified by Gravity Probe A / Galileo bounds); (d) Unruh conformal factor rho/c: report what it requires.

## T2 — Three discriminating fingerprints (CITED + REASONED)
For each of Landau critical velocity, quantized circulation, roton-like dispersion: state the superfluid-vacuum prediction absent from smooth GR, the best current constraint (real, DOI/arXiv-verified source), and status CONSTRAINED / UNCONSTRAINED / UNKNOWN.
PASS (for the deliverable): every citation verified to resolve (Crossref/arXiv) in citations_verified.json; each fingerprint gets a numeric bound where one exists, else UNKNOWN. No pass/fail on the theory itself from T2 except: if a fingerprint's minimal prediction is already excluded, mark EXCLUDED.

## T3 — Arrow-of-time split (MEASURED; 2D GPE, box)
Setup: 2D GPE, hbar=m=1, g n0 = 1 (c=1, xi=1), periodic box L=128 (256^2 grid, dx=0.5), split-step Fourier dt=0.02. Gaussian obstacle (V0=4 mu, width 3 xi) moving at v. LAMINAR arm v=0.20 c (sub-critical); TURBULENT arm v=0.70 c (super-critical, expected vortex shedding; 2D critical ~0.4 c, Frisch-Pomeau-Brachet 1992). Seeds 3000-3007 (8 per arm), seed sets 1e-3 white noise on psi0.
Loschmidt echo: forward T=80 with g; conjugate (time reversal, obstacle path reversed); forward T with g(1+eps), eps=1e-6 (also eps=0 and 1e-4 reported). F = |<psi0|psi_back>|^2/(N0 Nback).
Coarse-grained entropy: spectral occupation entropy S = -sum p_k ln p_k over radially binned (64 bins) |psi_k|^2, plus vortex count.
PRIMARY PASS (all must hold): (P1) mean F_lam(eps=1e-6) >= 0.99; (P2) mean F_turb(eps=1e-6) <= 0.5; (P3) dS_turb/dS_lam >= 5 with bootstrap 95% CI lower bound > 1 (if dS_lam <= 0, P3 passes when dS_turb 95% CI lower bound > 0 and dS_lam CI includes 0 or is below it); (P4) vortex count lam mean < 1, turb mean >= 4 at T.
Secondary: finite-T normal component via damped GPE (i - gamma) dpsi/dt, gamma=0.01, echo with eps=0 reported for both arms (expected: irreversible in both — arrow from normal component).
FAIL: any of P1-P4 fails; reported as-is, no threshold changes after the fact.

## T4 — Self-rendering analog computer: gain-dissipative condensate XY/Ising solver (MEASURED + CITED)
Model (Berloff et al. Nat. Mater. 2017; Kalinin & Berloff gain-dissipative scheme): dpsi_i/dt = (gamma_i - |psi_i|^2) psi_i - i U |psi_i|^2 psi_i + sum_j J_ij psi_j, gain feedback dgamma_i/dt = eps_g (1 - |psi_i|^2); U=0 baseline, U=0.5 reported. Ising arm adds resonant term h (psi_i*)  (2:1 pumping) projecting phases to {0, pi}.
Instances: XY — 40 random graphs N=8 (Gaussian J, density 0.5), seeds 3000-3039; Ising — 40 random graphs N=14 (J=±1, density 0.5), seeds 3100-3139.
Reference: XY — best of 2000 multistart L-BFGS (exact-grade, cross-checked on N=5 with 72-angle grid brute force); Ising — exact 2^N brute force.
Metric: per instance, analog solver best of 5 runs; ratio r = E_found/E_opt (energies negative), success = r >= 0.999.
PASS: XY median r >= 0.99 AND success rate >= 70%; Ising median r >= 0.99 AND exact ground state found in >= 70%. Baselines reported (random phases, single-run gradient descent) — no claim of speedup.
