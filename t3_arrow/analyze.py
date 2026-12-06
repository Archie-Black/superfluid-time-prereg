import json,glob,numpy as np
rng=np.random.default_rng(3500)
def boot(a,f=np.mean,B=10000):
    a=np.asarray(a); idx=rng.integers(0,len(a),(B,len(a))); s=f(a[idx],axis=1); return float(np.percentile(s,2.5)),float(np.percentile(s,97.5))
R={}
for v in ('0.20','0.70'):
    rs=[json.load(open(f)) for f in sorted(glob.glob(f'runs/run_v{v}_s*.json'))]
    d={}
    for k in ['dS','vortices','F_eps0','F_eps1e-06','F_eps0.0001','F_damped_gamma0.01','S_T','S_T_damped','norm_T','wall_s']:
        a=np.array([r[k] for r in rs],float); d[k]={'mean':float(a.mean()),'sd':float(a.std(ddof=1)),'ci95':boot(a),'min':float(a.min()),'max':float(a.max())}
    d['n']=len(rs); d['one_minus_F_eps1e-06']=[1-r['F_eps1e-06'] for r in rs]
    R['laminar' if v=='0.20' else 'turbulent']=d
L,T=R['laminar'],R['turbulent']
a=np.array([json.load(open(f))['dS'] for f in sorted(glob.glob('runs/run_v0.70_s*.json'))]); b=np.array([json.load(open(f))['dS'] for f in sorted(glob.glob('runs/run_v0.20_s*.json'))])
P1=L['F_eps1e-06']['mean']>=0.99; P2=T['F_eps1e-06']['mean']<=0.5
if L['dS']['mean']>0:
    idx=rng.integers(0,8,(10000,8)); ratio=a[idx].mean(1)/b[rng.integers(0,8,(10000,8))].mean(1); lo=np.percentile(ratio,2.5)
    P3=(a.mean()/b.mean()>=5) and lo>1; p3note=f'ratio {a.mean()/b.mean():.3g}, CI lo {lo:.3g}'
else:
    P3=(T['dS']['ci95'][0]>0) and (L['dS']['ci95'][1]<=0 or L['dS']['ci95'][0]<=0); p3note='dS_lam<=0 branch of prereg P3'
P4=L['vortices']['mean']<1 and T['vortices']['mean']>=4
R['verdict']={'P1_F_lam>=0.99':bool(P1),'P2_F_turb<=0.5':bool(P2),'P3_entropy':bool(P3),'P3_note':p3note,'P4_vortices':bool(P4),'PRIMARY_PASS':bool(P1 and P2 and P3 and P4)}
json.dump(R,open('t3_summary.json','w'),indent=1); print(json.dumps(R,indent=1))
