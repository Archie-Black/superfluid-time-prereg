---
title: "A pre-registered numerical examination of a superfluid-medium picture of time"
author: "John DeltakingZero Robitaille (OS V01D, independent researcher)"
date: "Preprint — 2026-12-06"
abstract: |
  A superfluid-medium picture of spacetime says: space is a frictionless medium, the local rate of time is set by the local flow speed of that medium, gravity is its inflow, and the arrow of time rides on defects (vortices) and the normal component rather than on the flow. We turn this into four small tests whose pass criteria were fixed and hashed before each run. (T1, derived) In river (Painlevé–Gullstrand) form, a clock at rest in a flow of speed v ticks at sqrt(1 - v^2/c^2); with Bernoulli inflow v^2 = -2 Phi sourced by Poisson's equation, the first-order redshift residual against general relativity is exactly zero and the exterior residual against Schwarzschild is zero at all orders, a known identity that here serves to list what the picture requires: an inflow v ∝ r^(-1/2) (a plain incompressible sink fails, giving a r^-4 law and 0.125 of the GR dilation at 2r) and clocks coupled only to the effective metric. (T2, cited) Three fingerprints of a superfluid vacuum — a Landau critical velocity, quantized circulation, and Bogoliubov/roton dispersion — are matched to published bounds (1 - v_L/c < 1.8e-22; m c^2 > 6.1e15 GeV; circulation unconstrained); none is excluded. (T3, measured) In a 2D Gross–Pitaevskii flow past a moving obstacle the evolution is reversible to round-off, but a pre-registered echo criterion at T = 80 failed; a post-hoc, separately registered addendum to T = 400 found a Lyapunov exponent about 36x larger in the vortex-shedding arm and a 6.6e9 ratio of echo loss, consistent with the arrow of time residing in vortices rather than in the flow. (T4, measured) A gain-dissipative condensate network found the XY and Ising ground states with 100% best-of-5 success on 40 instances each, qualitatively reproducing published results without any speed-up claim. These tests neither confirm nor refute the picture.
---

## 1. Motivation and scope
Superfluid-vacuum and analogue-gravity ideas are well developed [@unruh1981; @barcelo2011; @volovik2003]. This note does not propose new field equations. It asks what a *simple* version of one such picture implies when its consequences are checked mechanically, with pass criteria written down in advance. Everything is labeled DERIVED, MEASURED, CITED, REASONED, HYPOTHESIS or UNKNOWN. Code, raw per-seed outputs, hashes and the pre-registrations are in the repository (Section 7).

## 2. T1 — clock rate from flow speed (DERIVED, checked symbolically and to 50 digits)
With a medium flowing at velocity v relative to lab time and disturbances travelling at c relative to the medium, the cone condition gives the river metric $ds^2=-c^2dt^2+(dx-v\,dt)^2$ [@unruh1981; @hamilton2008]. A clock at fixed $x$ has $d\tau=\sqrt{1-v^2/c^2}\,dt$. For a steady irrotational frictionless inflow starting from rest at infinity, Bernoulli gives $v^2=-2\Phi$ with $\nabla^2\Phi=4\pi G\rho_m$, hence $v=\sqrt{2GM/r}$ outside mass $M$ and Newtonian gravity as the inflow's own acceleration. Then $d\tau/dt=\sqrt{1-2GM/(rc^2)}$.

*Result.* The residual to the weak-field GR formula $1+\Phi/c^2$ is zero at first order and the exterior residual to Schwarzschild is identically zero; the residual to the weak-field formula (GR's own second-order term) is $-2.4\times10^{-19}$ at Earth's surface, $-2.3\times10^{-12}$ at the Sun, $-1.8\times10^{-2}$ at a 1.4 M$_\odot$, 12 km neutron star. For a uniform-density sphere the interior residual to interior Schwarzschild is $-\tfrac38 y^2(1-s^2)^2$, $y=GM/Rc^2$, $s=r/R$.

*What this is and is not.* That the Painlevé–Gullstrand metric is Schwarzschild in free-fall coordinates is known [@hamilton2008]; no new mathematics is claimed. The informative part is what the picture *requires*: (i) $v\propto r^{-1/2}$, i.e. the medium must be compressed toward matter ($\rho\propto r^{-3/2}$) or absorbed by it — the pre-registered control of an incompressible point sink ($v\propto r^{-2}$) fails; (ii) matter fields must see only the effective metric (conformal factor constant), a stated HYPOTHESIS; (iii) only the static spherical sector is tested, and frame dragging and gravitational waves are not derived.

## 3. T2 — fingerprints (CITED, REASONED)
32 of 32 cited DOIs were verified against Crossref; two numbers were recalled from memory and are flagged in the repository. (F1) Landau critical velocity: from ultra-high-energy cosmic rays, $1-v_L/c<1.8\times10^{-22}$ under stated assumptions. (F2) Quantized circulation: unconstrained at the granularity level (Gravity Probe B's ~19% precision cannot resolve it); bounds on cosmic vorticity and strings constrain amount, not quantization. (F3) Bogoliubov dispersion with LHAASO limits gives $mc^2>6.1\times10^{15}$ GeV; a roton minimum must sit trans-Planckian or have $v_L\ge c(1-10^{-22})$. None of the three is excluded.

## 4. T3 — where the arrow lives (MEASURED, 2D Gross–Pitaevskii)
Setup: $\hbar=m=1$, $gn_0=1$, $256^2$ periodic grid, $L=128\xi$, Strang split-step $dt=0.02$; a Gaussian obstacle ($4\mu$, width $3\xi$) moves at $0.20c$ (laminar) or $0.70c$ (vortex shedding). Time reversal is complex conjugation with the obstacle path reversed; the Loschmidt echo $F$ perturbs $g\to g(1+\epsilon)$. The scheme is reversible to round-off: $F=1-O(10^{-15})$ at $\epsilon=0$ in both arms.

*Pre-registered T3 (T = 80, 8 seeds/arm): primary FAIL.* The turbulent echo was still $1-9.7\times10^{-12}$ (criterion $F\le0.5$). The other criteria passed: coarse-grained spectral entropy change $-0.0431$ (laminar) vs $+0.6105$ nats (turbulent), vortex counts 0 vs 16. With a damped GPE ($\gamma=0.01$, normal component) echo $F$ is $0.9602$ vs $0.7535$.

*Addendum T3b (registered after the T3 result and before its runs; 4 seeds/arm, T up to 400).* Twin-trajectory divergence gives a Lyapunov exponent $0.0507$ (turbulent) vs $0.0014$ (laminar), about 36x; at $T=400$ the turbulent echo has decayed to $F=0.246$ while the laminar echo is $1-1.1\times10^{-10}$, a ratio of echo loss $6.6\times10^{9}$. This is a post-hoc follow-up: the pre-registered T3 failure stands as recorded. A fresh seed (3300) reproduces the T = 80 numbers, including the pre-registered P2 failure (Section 7). The original T3b summary script was not retained; the shipped analysis script is a faithful rewrite from the raw runs and reproduces the T3b values above to the last digit.

*Reading (REASONED).* The flow equation carries no arrow; irreversibility in practice appears once vortices and chaos develop, or when a normal component is added.

## 5. T4 — analog condensate solver (MEASURED, CITED)
A network of gain-dissipative condensates [@berloff2017; @kalinin2018] solved XY (N = 8, 40 instances) and Ising (N = 14, 40 instances, exact brute-force reference) with 100% best-of-5 success; single-shot 99.5% (XY) and 82% (Ising). No speed-up claim: at these sizes a classical multistart is trivial.

## 6. Limitations
Static spherical sector only; inflow law imposed, not derived from superfluid hydrodynamics; clocks assumed to couple to the effective metric; T3 is 2D with near-replicate seeds; T3b is post-hoc; T4 is small; whether any real superfluid yields the required $r^{-1/2}$ absorbing inflow is UNKNOWN. These results neither confirm nor refute the picture.

## 7. Availability
Repository <https://github.com/Archie-Black/superfluid-time-prereg>; archival DOI pending; pre-registration hashes: PREREG.md `2306d5d5…6b604d`, PREREG_T3b.md `0915296c…8408bd`. License: Apache-2.0.

## Disclosure
Analysis code and text were prepared with AI coding/writing assistance under the author's direction; the author is responsible. (Check the target archive's current policy before submitting.)

## References
:::{#refs}
:::
