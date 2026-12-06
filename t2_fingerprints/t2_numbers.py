# T2 derived numbers from cited bounds (DERIVED from CITED)
import math, json
hbar=1.054571817e-34; c=299792458; G=6.67430e-11; h=2*math.pi*hbar
mP=math.sqrt(hbar*c/G); EPl_GeV=1.22089e19
out={}
# Bogoliubov (GPE) dispersion E^2=(pc)^2(1+(pc)^2/(4 (mc^2)^2)) -> E_LV2 = 2 m c^2 ; LHAASO 2022: E_LV2 > 1e-3 M_pl
out['bogoliubov_quadratic_scale_bound_GeV']=1e-3*EPl_GeV/2   # m c^2 > this
out['bogoliubov_quadratic_scale_bound_GeV_from_GRB221009A_subluminal_n/a']='GRB bound applies to subluminal; Bogoliubov is superluminal -> LHAASO 2022 governs'
# Landau velocity from UHECR survival: proton E=5e19 eV, gamma = E/(m_p c^2)
gam=5e19/938.272e6; out['UHECR_gamma']=gam; out['1-vL/c_upper_bound']=1/(2*gam**2)
# Quantized circulation: kappa=h/m, vortex areal density n=2*Omega/kappa, spacing d=1/sqrt(n)
for name,m in [('Planck-mass medium',mP),('GUT 1e16 GeV',1e16*1.78266192e-27),('electron-mass',9.109e-31)]:
    kap=h/m
    for site,Om in [('Earth frame-dragging (GP-B 39.2 mas/yr)',39.2e-3/3600*math.pi/180/3.15576e7),('Earth rotation 7.29e-5 rad/s',7.2921e-5)]:
        n=2*Om/kap; out[f'vortex spacing [{name}] [{site}] m']=1/math.sqrt(n)
json.dump(out,open('t2_numbers.json','w'),indent=1); print(json.dumps(out,indent=1))
