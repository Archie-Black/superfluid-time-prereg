# T1 — Flow speed sets clock rate; redshift from matter density → inflow → buoyancy depth
Machine check: derive.py (sympy 1.14 + mpmath 50 digits) → t1_results.json.

## 1. Medium + flow → metric (DERIVED; CITED: Unruh 1981; Hamilton & Lisle 2008; Barceló–Liberati–Visser 2011)
Let the medium flow with velocity field v(x) relative to absolute (lab) time t, and let disturbances in it travel at c relative to the medium. A signal at x moves with dx/dt = v ± c n̂, so the cone condition is |dx − v dt|² = c² dt². The metric whose null cone that is:
  ds² = −c² dt² + (dx − v dt)²        (river / Gullstrand–Painlevé form; Unruh acoustic metric with ρ/c_s = const)
The (t,r) block has determinant −c² for every v (DERIVED, sympy) — the metric is non-degenerate even where v = c (a horizon is just where the inflow reaches signal speed).

## 2. Local flow speed sets the clock rate (DERIVED)
A clock held fixed (dx = 0) in a region where the medium streams past at speed |v|:
  dτ = √(1 − v²/c²) dt.
Clock rate is a function of local flow speed only. Faster medium through you ⇒ slower clock. This is the author's "time is the flow rate" made exact.

## 3. Matter density → inflow → buoyancy depth (DERIVED)
- Matter density ρ_m sources a potential: ∇²Φ = 4πGρ_m.
- "Buoyancy": a steady, irrotational, frictionless inflow that starts at rest far away obeys Bernoulli: ½v² + Φ = 0, so v² = −2Φ (depth below the far-field level = −Φ). Equivalent statement: ∇²(v²) = −8πGρ_m (sympy check residual 0 for uniform sphere).
- Exterior of mass M: v = √(2GM/r). The medium's own acceleration v dv/dr = −GM/r² — Newtonian gravity falls out as the medium's inflow acceleration.
- Clock: dτ/dt = √(1 − 2GM/(rc²)).

## 4. Residual vs GR (DERIVED; numeric MEASURED at 50 digits)
- Exterior vs full Schwarzschild: residual ≡ 0 symbolically (all orders). This is the known result that the PG/river metric IS Schwarzschild in free-fall coordinates (Hamilton & Lisle 2008, CITED).
- Against the GR weak-field formula dτ/dt ≈ 1 + Φ/c² (= 1 − x, x = GM/rc²): first-order residual = 0 exactly; full residual = −x²/2 − x³/2 − … , which is GR's own nonlinear term (the model equals GR; the weak-field formula is the approximation).
  | Site | x | model − GR exact | model − weak-field |
  |---|---|---|---|
  | Earth surface | 6.961e−10 | 0 | −2.42e−19 |
  | GPS orbit | 1.670e−10 | 0 | −1.39e−20 |
  | Sun surface | 2.123e−6 | 0 | −2.25e−12 |
  | Sirius B | 2.597e−4 | 0 | −3.37e−8 |
  | 1.4 M☉ NS, 12 km | 0.1723 | 0 | −1.81e−2 |
- Redshift between two radii: Δν/ν = ΔΦ/c² at first order — identical to GR and to Pound–Rebka (1960), Gravity Probe A (Vessot 1980) and Galileo (Delva 2018: fractional deviation (+0.19 ± 2.48)×10⁻⁵, CITED-verified abstract).
- Interior (uniform-density sphere, Newtonian Φ inside, v² = −2Φ) vs interior Schwarzschild: residual = −(3/8) y² (1 − s²)², y = GM/(Rc²), s = r/R. Zero at the surface, O(y²) inside; −1.8e−19 at Earth's centre. First order exact.

## 5. Regime of validity and what the derivation REQUIRES (DERIVED + REASONED)
PASS (pre-registered criterion: first-order residual exactly 0) — but only under three conditions, which are now explicit physics claims of the theory:
1. Inflow profile v ∝ r^(−1/2). A conserved incompressible medium with a point sink gives v = Q/4πr² instead ⇒ clock shift ∝ r⁻⁴; matched at r it gives only 0.125 of GR's dilation at 2r. Falsified by GP-A/Galileo 1/r tests (null-model control: FAILS, as pre-registered). So the medium must either be compressed toward mass (ρ_medium ∝ r^(−3/2)) or be genuinely absorbed by matter (a true sink, Ṁ = 4πr²ρv) — "matter is a sink" is not optional decoration, it is required.
2. Clocks couple to the effective metric, not to fluid density: in Unruh's full metric the conformal factor ρ/c_s multiplies everything; with ρ ∝ r^(−3/2) it would add an O(1) (r₂/r₁)^(3/4) factor and destroy agreement. Exact GR needs ρ/c_s = const along the flow (Volovik's position: matter fields see only the effective metric). HYPOTHESIS flagged.
3. Only the static, spherically symmetric sector is tested. Rotation (Kerr/frame dragging) maps to a swirling river (Hamilton–Lisle extend this), gravitational waves and the full Einstein dynamics are NOT derived from fluid dynamics here — the inflow is posited to satisfy ∇²(v²) = −8πGρ_m, not derived from GPE hydrodynamics. UNKNOWN whether any real superfluid equation of state produces it dynamically (this is the open problem of the whole superfluid-vacuum program; Jacobson 1995 / Verlinde 2011 sit on the emergent side).
