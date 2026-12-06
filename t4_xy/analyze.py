import json,numpy as np
r=json.load(open('t4_raw.json')); rng=np.random.default_rng(3600)
def ci(x,f=np.mean):
    x=np.asarray(x,float); s=[f(x[rng.integers(0,len(x),len(x))]) for _ in range(10000)]; return [float(np.percentile(s,2.5)),float(np.percentile(s,97.5))]
def wilson(k,n,z=1.96):
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/d; return [float(c-h),float(c+h)]
S={}
for arm,key in [('xy','analog_runs'),('xy','analog_U0.5_runs'),('xy','gd_runs'),('ising','analog_runs')]:
    rat=[min(d[key])/d['Eopt'] for d in r[arm]]; succ=[x>=0.999 for x in rat]
    single=[x/d['Eopt']>=0.999 for d in r[arm] for x in d[key]]
    S[f'{arm}:{key}']={'median_ratio_best5':float(np.median(rat)),'median_ci95':ci(rat,np.median),'min_ratio':float(min(rat)),
      'success_best5':float(np.mean(succ)),'success_best5_wilson95':wilson(sum(succ),len(succ)),'success_single_run':float(np.mean(single)),'single_wilson95':wilson(sum(single),len(single)),'n_instances':len(rat)}
S['random_baseline_median_ratio']={'xy':float(np.median([d['random_mean']/d['Eopt'] for d in r['xy']])),'ising':float(np.median([d['random_mean']/d['Eopt'] for d in r['ising']]))}
S['crosscheck_N5_grid72']=r['crosscheck']
x=S['xy:analog_runs']; i=S['ising:analog_runs']
S['verdict']={'XY_median>=0.99':x['median_ratio_best5']>=0.99,'XY_success>=0.70':x['success_best5']>=0.70,'Ising_median>=0.99':i['median_ratio_best5']>=0.99,'Ising_exact>=0.70':i['success_best5']>=0.70}
S['verdict']['PASS']=all(S['verdict'].values())
json.dump(S,open('t4_summary.json','w'),indent=1); print(json.dumps(S,indent=1))
