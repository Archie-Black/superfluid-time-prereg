#!/usr/bin/env python3
"""T3: arrow-of-time split. 2D GPE Loschmidt echo, laminar vs turbulent obstacle flow.
Pre-registered in prereg/PREREG.md (sha256 2306d5d5...). Box-light."""
import numpy as np, json, sys, time, os
from scipy import fft as sfft

L=128.0; N=256; dx=L/N; dt=0.02; T=80.0; RAMP=10.0
g=1.0; mu=1.0; V0=4.0*mu; W=3.0
x=(np.arange(N)-N//2)*dx; X,Y=np.meshgrid(x,x,indexing='ij')
k=2*np.pi*sfft.fftfreq(N,d=dx); KX,KY=np.meshgrid(k,k,indexing='ij'); K2=KX**2+KY**2
KMAG=np.sqrt(K2); BINS=np.linspace(0,KMAG.max()+1e-9,65)
BIDX=np.digitize(KMAG.ravel(),BINS)-1
X0=-30.0
def Vt(t,v,reverse=False):
    tt = (T - t) if reverse else t
    amp = V0*min(tt/RAMP,1.0) if tt>0 else 0.0
    xc = X0 + v*tt
    ddx = (X-xc+L/2)%L - L/2
    return amp*np.exp(-(ddx**2+Y**2)/(2*W**2)), xc
def step(psi,t,v,gg,reverse,gam):
    V,_=Vt(t+dt/2,v,reverse)
    f=-(1j+gam)/(1+gam**2)
    psi=psi*np.exp(f*(V+gg*np.abs(psi)**2-mu)*dt/2)
    psi=sfft.ifft2(np.exp(f*0.5*K2*dt)*sfft.fft2(psi))
    psi=psi*np.exp(f*(V+gg*np.abs(psi)**2-mu)*dt/2)
    return psi
def run(psi,v,gg,reverse,gam=0.0):
    n=int(round(T/dt)); t=0.0
    for i in range(n):
        psi=step(psi,t,v,gg,reverse,gam); t+=dt
    return psi
def spec_entropy(psi):
    pk=np.abs(sfft.fft2(psi)).ravel()**2
    b=np.bincount(BIDX,weights=pk,minlength=64)[:64]; p=b/b.sum(); p=p[p>0]
    return float(-(p*np.log(p)).sum())
def vortex_count(psi,v,t_end_xc):
    ph=np.angle(psi)
    def w(a): return (a+np.pi)%(2*np.pi)-np.pi
    d1=w(np.roll(ph,-1,0)-ph); d2=w(np.roll(np.roll(ph,-1,0),-1,1)-np.roll(ph,-1,0))
    d3=w(np.roll(ph,-1,1)-np.roll(np.roll(ph,-1,0),-1,1)); d4=w(ph-np.roll(ph,-1,1))
    wind=np.rint((d1+d2+d3+d4)/(2*np.pi))
    ddx=(X-t_end_xc+L/2)%L-L/2
    mask=(np.sqrt(ddx**2+Y**2)>2.5*W)   # exclude obstacle core
    return int(np.abs(wind[mask]).sum()), int(wind[mask].sum())
def fid(a,b):
    return float(np.abs(np.vdot(a,b))**2/(np.vdot(a,a).real*np.vdot(b,b).real))
def one(seed,v):
    rng=np.random.default_rng(seed)
    psi0=(1.0+1e-3*(rng.standard_normal((N,N))+1j*rng.standard_normal((N,N)))).astype(complex)
    out={'seed':seed,'v':v}; t0=time.time()
    S0=spec_entropy(psi0)
    # entropy after ramp (t=RAMP) and at T
    n_r=int(round(RAMP/dt)); psi=psi0.copy(); t=0.0
    for i in range(n_r): psi=step(psi,t,v,g,False,0.0); t+=dt
    S_r=spec_entropy(psi)
    for i in range(int(round(T/dt))-n_r): psi=step(psi,t,v,g,False,0.0); t+=dt
    psiT=psi; S_T=spec_entropy(psiT)
    _,xcT=Vt(T,v)
    vc,vnet=vortex_count(psiT,v,xcT)
    out.update(S0=S0,S_ramp=S_r,S_T=S_T,dS=S_T-S_r,vortices=vc,net_winding=vnet,
               norm_T=float(np.mean(np.abs(psiT)**2)))
    for eps in (0.0,1e-6,1e-4):
        back=run(np.conj(psiT),v,g*(1+eps),True)
        out[f'F_eps{eps:g}']=fid(np.conj(psi0),back)
    # finite-T normal component (damped GPE), eps=0
    gam=0.01
    pd=run(psi0.copy(),v,g,False,gam); bd=run(np.conj(pd),v,g,True,gam)
    out['F_damped_gamma0.01']=fid(np.conj(psi0),bd); out['S_T_damped']=spec_entropy(pd)
    out['wall_s']=time.time()-t0
    return out
if __name__=='__main__':
    seed=int(sys.argv[1]); v=float(sys.argv[2]); od=sys.argv[3]
    assert seed>=3000
    fn=f'{od}/run_v{v:.2f}_s{seed}.json'
    if os.path.exists(fn): print('skip',fn); sys.exit(0)
    r=one(seed,v); json.dump(r,open(fn+'.tmp','w'),indent=1); os.replace(fn+'.tmp',fn); print(json.dumps(r))
