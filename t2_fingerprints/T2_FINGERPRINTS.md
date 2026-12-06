# T2 — Three discriminating fingerprints: superfluid vacuum vs smooth GR spacetime
Numbers: t2_numbers.py → t2_numbers.json. Sources: ../citations/citations_verified.json (32 DOIs Crossref-verified; key bounds checked against fetched arXiv abstracts unless marked CITED-recall).
Shared premise (REASONED): a superfluid vacuum has a rest frame (the medium's own frame) and a microscopic scale (constituent mass m, healing length ξ). Smooth GR has neither. All three fingerprints are faces of that.

## F1 — Landau critical velocity
- Superfluid-vacuum prediction: there is a speed v_L = min ε(p)/p relative to the medium above which a moving object dissipates by shedding quasiparticles (vacuum Cherenkov / "friction against time"). Below v_L: exactly frictionless (owner's "frictionless" claim). If the vacuum spectrum is exactly ε = cp then v_L = c and nothing is visible; any deviation shows up as Lorentz violation (LIV) tied to a preferred frame. (REASONED; CITED Volovik 2003; Mattingly 2005; Liberati & Maccione 2009.)
- GR: no preferred frame, no critical speed except c itself.
- Lab: Landau criterion verified in He-II and BECs; in 2D GPE vortex shedding past an obstacle sets in at ≈0.4 c_s (Frisch–Pomeau–Rica 1992, CITED) — reproduced in this program's T3 (laminar 0.20 c vs vortex-shedding 0.70 c).
- Constraints: (a) UHECR protons observed beyond 5×10¹⁹ eV (Auger 2020, CITED) ⇒ γ ≈ 5.3×10¹⁰; if they move at that γ relative to the medium frame and couple to its quasiparticles, 1 − v_L/c < 1.8×10⁻²² (DERIVED from CITED, assumption REASONED). (b) Crab 100 MeV synchrotron rules out a maximum electron speed below c of the relevant LIV type (Jacobson–Liberati–Mattingly 2003, CITED). (c) Photon-sector: LHAASO E_LV,1 > ~10⁵ M_Pl superluminal (2022), GRB 221009A E_QG,1 > 10 E_Pl subluminal (2024) (CITED-abstract).
- Status: CONSTRAINED — any linear-order v_L deficit is excluded far beyond Planck scale. The superfluid vacuum survives only if its IR spectrum is relativistic to extraordinary precision (Volovik's emergent-Lorentz scenario). Not EXCLUDED.

## F2 — Quantized circulation
- Prediction: the medium can rotate only by threading quantized vortices, circulation κ = h/m. Frame dragging around a spinning mass must be a vortex array of areal density 2Ω/κ; cosmic-scale vortex lines are line defects (cosmic-string-like). (REASONED; CITED Onsager 1949; Vinen 1961 measured single quanta in He-II.)
- GR: frame dragging is a smooth field (Lense–Thirring); no quantum of rotation.
- Numbers (DERIVED): for a Planck-mass constituent, vortex spacing needed to carry Earth's measured frame dragging (GP-B −37.2 ± 7.2 mas/yr vs GR −39.2; Everitt 2011, CITED-abstract) is ≈1.6 µm; for m = 10¹⁶ GeV ≈ 56 µm; for an electron-mass constituent ≈ 2.5×10⁵ m (that coarse a granularity would make frame dragging lumpy on orbital scales — REASONED, but GP-B's ±19% precision cannot see granularity at all).
- Constraints: global cosmic vorticity (σ_V/H)₀ < 4.7×10⁻¹¹ (95%) (Saadeh 2016, CITED-abstract); line defects Gμ/c² < 1.5×10⁻⁷ (Planck 2013 XXV, CITED-abstract).
- Status: UNCONSTRAINED at the granularity level (UNKNOWN) — no experiment resolves frame dragging below ~20% let alone µm vortex spacing. Cosmic vorticity and string tension are constrained but those bound the amount of large-scale rotation/defects, not the quantization itself. Best discriminating handle (HYPOTHESIS): Tkachenko-like collective modes of a vacuum vortex lattice around rapidly rotating neutron stars/BH spin-down noise.

## F3 — Roton-like dispersion
- Prediction: a real superfluid's dispersion bends away from linear at high momentum — Bogoliubov ε² = (pc)²[1 + (pc)²/(4(mc²)²)] (superluminal quadratic) and, in strongly correlated liquids, a maxon–roton minimum (He-II: measured by Henshaw & Woods 1961, CITED) where group velocity → 0 and v_L drops to Δ/p₀ < c. GR + standard model: exact ε = cp to all energies.
- Constraint on the GPE (Bogoliubov) form (DERIVED from CITED): E_LV,2 = 2mc² and LHAASO 2022 gives E_LV,2 > 10⁻³ M_Pl ⇒ m c² > 6.1×10¹⁵ GeV. So a GPE-like vacuum's constituents must be at least GUT-scale heavy. Subluminal quadratic (roton-side bending) bounded by E_QG,2 > 6×10⁻⁸ E_Pl (LHAASO GRB 221009A).
- A roton minimum below the Planck scale would put v_L = Δ/p₀ < c and collide with F1 bounds ⇒ any roton minimum must sit at p₀ ≳ trans-Planckian or have v_L ≥ c(1 − 10⁻²²) (DERIVED/REASONED).
- Status: CONSTRAINED (Bogoliubov scale ≥ 6×10¹⁵ GeV); roton minimum itself UNKNOWN (trans-Planckian, no data).
- Supporting lab fact (CITED): the acoustic-metric physics underlying T1 is real — analogue Hawking radiation observed in BECs (Steinhauer 2016; Muñoz de Nova et al. 2019).

## Bottom line (REASONED)
None of the three fingerprints is EXCLUDED. Two are tightly CONSTRAINED (Landau velocity, high-energy dispersion: the medium must be relativistic to ≲10⁻²² and its granularity ≥ GUT scale); quantized circulation is UNCONSTRAINED. The theory is consistent with all present data only as a Planck/GUT-scale medium — which is the Volovik regime.
