#!/usr/bin/env python3
"""T4: gain-dissipative condensate network (Berloff et al. Nat Mater 2017 / Kalinin-Berloff) as XY & Ising minimizer.
Pre-registered: prereg/PREREG.md. Box-light."""
import numpy as np, json, itertools, time, os
from scipy.integrate import solve_ivp
from scipy.optimize import minimize

def rand_graph(n,seed,kind):
    rng=np.random.default_rng(seed)
    A=np.triu(rng.random((n,n))<0.5,1)
    J=(rng.standard_normal((n,n)) if kind=='xy' else rng.choice([-1.0,1.0],(n,n)))*A
    J=J+J.T
    if not np.any(J): J[0,1]=J[1,0]=1.0
    return J
def E_xy(th,J): d=th[:,None]-th[None,:]; return -0.5*np.sum(J*np.cos(d))
def gradE(th,J): return np.sum(J*np.sin(th[:,None]-th[None,:]),axis=1)
def E_is(s,J): return -0.5*s@J@s
def analog(J,rng,U=0.0,ising=False,tmax=400.0,eps=0.1,hmax=1.0):
    n=len(J); Js=J/np.max(np.abs(np.linalg.eigvalsh(J)))
    psi0=1e-2*(rng.standard_normal(n)+1j*rng.standard_normal(n)); g0=-1.0*np.ones(n)
    def f(t,y):
        p=y[:n]+1j*y[n:2*n]; gm=y[2*n:]; a2=np.abs(p)**2
        dp=(gm-a2)*p-1j*U*a2*p+Js@p
        if ising: dp+= hmax*min(t/(0.5*tmax),1.0)*np.conj(p)
        dg=eps*(1.0-a2)
        return np.concatenate([dp.real,dp.imag,dg])
    sol=solve_ivp(f,(0,tmax),np.concatenate([psi0.real,psi0.imag,g0]),rtol=1e-8,atol=1e-10,method='DOP853')
    p=sol.y[:n,-1]+1j*sol.y[n:2*n,-1]
    amp=np.abs(p)
    if ising:
        s=np.sign(p.real); s[s==0]=1; return E_is(s,J),{'amp_spread':float(amp.std()/amp.mean())}
    th=np.angle(p); return E_xy(th,J),{'amp_spread':float(amp.std()/amp.mean())}
def gd_once(J,rng):
    th=rng.uniform(0,2*np.pi,len(J)); r=minimize(E_xy,th,args=(J,),jac=gradE,method='L-BFGS-B'); return r.fun
def xy_ref(J,seed,starts=2000):
    rng=np.random.default_rng(seed); best=np.inf
    for _ in range(starts): best=min(best,gd_once(J,rng))
    return best
def brute_xy_grid(J,m=72):
    n=len(J); a=np.arange(m)*2*np.pi/m; best=np.inf
    for combo in itertools.product(range(m),repeat=n-2):
        th_rest=a[list(combo)]
        th=np.zeros((m,n)); th[:,1]=a; th[:,2:]=th_rest
        d=th[:,:,None]-th[:,None,:]; e=-0.5*np.sum(J*np.cos(d),axis=(1,2)); best=min(best,e.min())
    return best
def brute_ising(J):
    n=len(J); S=np.array(list(itertools.product([-1,1],repeat=n)),float)
    return float(np.min(-0.5*np.einsum('ki,ij,kj->k',S,J,S)))
def xy_inst(sd):
    J=rand_graph(8,sd,'xy'); Eopt=xy_ref(J,sd+20000)
    rng=np.random.default_rng(sd+30000)
    runs=[analog(J,rng)[0] for _ in range(5)]; runsU=[analog(J,rng,U=0.5)[0] for _ in range(5)]
    rnd=float(np.mean([E_xy(rng.uniform(0,2*np.pi,8),J) for _ in range(200)]))
    gd=[float(gd_once(J,rng)) for _ in range(5)]
    return {'seed':sd,'Eopt':float(Eopt),'analog_runs':[float(x) for x in runs],'analog_U0.5_runs':[float(x) for x in runsU],'random_mean':rnd,'gd_runs':gd}
if __name__=='__main__':
    res={'xy':[],'ising':[],'crosscheck':[]}; t0=time.time()
    # Cross-check XY reference against grid brute force on N=5 (seeds 3200-3202)
    for sd in (3200,3201,3202):
        J=rand_graph(5,sd,'xy'); gb=brute_xy_grid(J); rf=xy_ref(J,sd+10000,500)
        res['crosscheck'].append({'seed':sd,'grid72':gb,'multistart':rf,'multistart_minus_grid':rf-gb})
    from multiprocessing import Pool
    with Pool(3) as P: res['xy']=P.map(xy_inst,range(3000,3040))
    for sd in range(3100,3140):
        J=rand_graph(14,sd,'ising'); Eopt=brute_ising(J); rng=np.random.default_rng(sd+30000)
        runs=[float(analog(J,rng,ising=True)[0]) for _ in range(5)]
        S=rng.choice([-1.0,1.0],(200,14)); rnd=float(np.mean(-0.5*np.einsum('ki,ij,kj->k',S,J,S)))
        res['ising'].append({'seed':sd,'Eopt':Eopt,'analog_runs':runs,'random_mean':rnd})
    res['wall_s']=time.time()-t0
    json.dump(res,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'t4_raw.json'),'w'),indent=1); print('done',res['wall_s'])
