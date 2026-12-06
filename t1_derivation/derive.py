#!/usr/bin/env python3
"""T1: river/acoustic metric -> clock rate -> weak-field redshift; residual vs GR. Symbolic (sympy) + numeric (mpmath, 50 digits)."""
import sympy as sp, mpmath as mp, json, os
mp.mp.dps=50
t,r,c,G,M,R,v,rho,cs=sp.symbols('t r c G M R v rho c_s',positive=True)
x=sp.symbols('x',positive=True)  # x = GM/(r c^2)
out={}
# 1. River (PG) metric ds^2 = -c^2 dt^2 + (dr - v dt)^2 ; static observer dr=0 -> dtau^2 = (c^2 - v^2)dt^2/c^2
ginv_tt=None
dtau_dt=sp.sqrt(1-v**2/c**2)
out['clock_factor_general']=str(dtau_dt)
# Check metric is Lorentzian & g_tt
g=sp.Matrix([[-(c**2-v**2), -v],[-v,1]])   # (t,r) block with dr - v dt, v = inflow signed (v<0 inward handled by sign)
out['det_tr_block']=str(sp.simplify(g.det()))   # = -c^2 : non-degenerate even at horizon v=c
# 2. Buoyancy inflow: Bernoulli for steady irrotational flow of medium falling from rest at infinity: v^2/2 + Phi = 0
Phi_ext=-G*M/r
v_b=sp.sqrt(-2*Phi_ext)
model=sp.sqrt(1-v_b**2/c**2)
GR_exact=sp.sqrt(1-2*G*M/(r*c**2))
res_exact=sp.simplify(model-GR_exact)
out['exterior_residual_vs_Schwarzschild_exact']=str(res_exact)
# Weak-field GR formula: 1 + Phi/c^2
weak=1+Phi_ext/c**2
ser=sp.series(model.subs(G*M,x*r*c**2).subs(G,x*r*c**2/M),x,0,4).removeO()
out['model_series_in_x']=str(sp.expand(ser))
first_order_res=sp.simplify(sp.series(model.subs(G,x*r*c**2/M),x,0,2).removeO()-(1-x))
out['first_order_residual_vs_weak_field']=str(first_order_res)
out['residual_vs_weak_field_leading']='-x^2/2 - x^3/2 - ... (x=GM/(rc^2)); this is the GR nonlinear correction, i.e. model == GR, weak-field formula is the approximation'
# Redshift between two radii, weak field
r1,r2=sp.symbols('r1 r2',positive=True)
z=sp.sqrt(1-2*G*M/(r2*c**2))/sp.sqrt(1-2*G*M/(r1*c**2))-1   # emitter r1 (deep), receiver r2 -> received freq ratio
# 3. Interior: uniform density sphere, Newtonian Phi interior, buoyancy v^2=-2Phi, vs interior Schwarzschild
Phi_int=-G*M*(3*R**2-r**2)/(2*R**3)
model_int=sp.sqrt(1+2*Phi_int/c**2)
GR_int=sp.Rational(3,2)*sp.sqrt(1-2*G*M/(R*c**2))-sp.Rational(1,2)*sp.sqrt(1-2*G*M*r**2/(R**3*c**2))
y,s=sp.symbols('y s',positive=True)  # y=GM/(Rc^2), s=r/R
mi=model_int.subs({G:y*R*c**2/M}).subs(r,s*R); gi=GR_int.subs({G:y*R*c**2/M}).subs(r,s*R)
di=sp.simplify(sp.series(mi-gi,y,0,3).removeO())
out['interior_residual_series_y']=str(sp.factor(di))
# Poisson check: v^2=-2Phi with nabla^2 Phi = 4 pi G rho_m  -> (1/r^2) d/dr (r^2 d(v^2)/dr) = -8 pi G rho_m
rho_m=sp.symbols('rho_m',positive=True)
lap=sp.simplify(sp.diff(r**2*sp.diff(-Phi_int*2,r),r)/r**2)
out['interior_poisson_check (nabla^2 v^2 should = -8 pi G rho_m, rho_m=3M/(4 pi R^3))']=str(sp.simplify(lap+8*sp.pi*G*3*M/(4*sp.pi*R**3)))
# 4. Null control: incompressible sink, continuity v = Q/(4 pi r^2); calibrate to match at r0
Q,r0=sp.symbols('Q r0',positive=True)
v_inc=Q/(4*sp.pi*r**2)
clock_inc=sp.sqrt(1-v_inc**2/c**2)
out['incompressible_sink_weak_field_clock']=str(sp.series(clock_inc,Q,0,3).removeO())
out['incompressible_sink_radial_law']='1 - Q^2/(32 pi^2 c^2 r^4): redshift ~ r^-4, not r^-1 -> FALSIFIED'
# compressible continuity required for buoyancy profile: rho_med * v * r^2 = const with v ~ r^-1/2 -> rho_med ~ r^-3/2
out['continuity_required_density']='rho_medium ∝ r^(-3/2) (medium is compressed toward mass) OR medium is not conserved (sink absorbs it: dot M_med = 4 pi r^2 rho v)'
# 5. Unruh acoustic metric conformal factor: g = (rho/c_s)[-(c_s^2-v^2)dt^2 - 2 v dr dt + dr^2]
# static clock factor including conformal factor Omega = sqrt(rho/c_s)/sqrt(rho_inf/c_inf)
out['unruh_conformal_note']='Null rays (phonon paths) are conformally invariant; static-clock redshift ratio picks up sqrt(Omega(r1)/Omega(r2)). With rho∝r^-3/2 and constant c_s the extra factor (r2/r1)^(3/4) is O(1), not O(GM/rc^2) -> exact GR match needs Omega=rho/c_s const (river model / Volovik: matter clocks couple to effective metric, not fluid density)'
# Numeric table
cases={'Earth surface':(3.986004418e14,6.371e6),'GPS orbit (r=26560 km)':(3.986004418e14,2.656e7),
 'Sun surface':(1.32712440018e20,6.957e8),'Sirius B (WD)':(1.32712440018e20*1.02,5.8e6),'Neutron star 1.4Msun R=12km':(1.32712440018e20*1.4,1.2e4)}
cc=mp.mpf(299792458)
tab={}
for k,(GMv,rv) in cases.items():
    X=mp.mpf(GMv)/(mp.mpf(rv)*cc**2)
    m=mp.sqrt(1-2*X); gr=mp.sqrt(1-2*X); wk=1-X
    tab[k]={'x=GM/rc^2':mp.nstr(X,8),'model_minus_GRexact':mp.nstr(m-gr,5),'model_minus_weakfield':mp.nstr(m-wk,8),
            'incompressible_sink_matched_at_r_vs_GR_at_2r':None}
    # null control: match sink clock to GR at r, then compare at 2r
    vq2=2*X*cc**2  # v^2 at r
    Qv=mp.sqrt(vq2)*4*mp.pi*mp.mpf(rv)**2
    v2r=Qv/(4*mp.pi*(2*mp.mpf(rv))**2)
    inc=mp.sqrt(1-v2r**2/cc**2); gr2=mp.sqrt(1-2*X/2)
    tab[k]['incompressible_sink_matched_at_r_vs_GR_at_2r']=mp.nstr((1-inc)/(1-gr2),6)+' (ratio of time-dilation; GR=1)'
out['numeric']=tab
json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'t1_results.json'),'w'),indent=1)
print(json.dumps(out,indent=1))
