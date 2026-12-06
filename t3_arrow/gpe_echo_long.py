#!/usr/bin/env python3
"""T3b long-horizon echo + twin-trajectory Lyapunov (prereg PREREG_T3b.md)."""
import numpy as np, json, sys, os, time
import gpe_echo as G
HZ=[100.0,200.0,300.0,400.0]
def main(seed,v,od):
    fn=f'{od}/long_v{v:.2f}_s{seed}.json'
    if os.path.exists(fn): return
    rng=np.random.default_rng(seed); N=G.N
    psi0=(1.0+1e-3*(rng.standard_normal((N,N))+1j*rng.standard_normal((N,N)))).astype(complex)
    psib=psi0+1e-8*(rng.standard_normal((N,N))+1j*rng.standard_normal((N,N)))
    t0=time.time(); a=psi0.copy(); b=psib.copy(); t=0.0; saves={}; D=[]
    nsteps=int(round(HZ[-1]/G.dt)); every=int(round(5.0/G.dt))
    G.T=HZ[-1]  # forward potential uses t directly (reverse=False ignores T)
    for i in range(1,nsteps+1):
        a=G.step(a,t,v,G.g,False,0.0); b=G.step(b,t,v,G.g,False,0.0); t+=G.dt
        if i%every==0: D.append([t,float(np.linalg.norm(a-b)/np.linalg.norm(a))])
        for h in HZ:
            if abs(t-h)<G.dt/2: saves[h]=a.copy()
    out={'seed':seed,'v':v,'D':D}
    for h in HZ:
        G.T=h; back=G.run(np.conj(saves[h]),v,G.g*(1+1e-6),True)
        out[f'F_T{int(h)}']=G.fid(np.conj(psi0),back)
    G.T=80.0
    tt=np.array([d[0] for d in D]); ld=np.log([d[1] for d in D]); m=(tt>=100)
    out['lambda']=float(np.polyfit(tt[m],ld[m],1)[0]); out['wall_s']=time.time()-t0
    json.dump(out,open(fn+'.tmp','w')); os.replace(fn+'.tmp',fn); print(seed,v,out['lambda'],[out[f'F_T{int(h)}'] for h in HZ])
if __name__=='__main__':
    s=int(sys.argv[1]); assert s>=3000; main(s,float(sys.argv[2]),sys.argv[3])
