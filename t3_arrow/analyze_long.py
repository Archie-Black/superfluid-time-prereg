#!/usr/bin/env python3
"""T3b (pre-registered addendum, prereg/PREREG_T3b.md): summarise runs_long/*.json.
NOTE: the original T3b summary (t3b_summary.json) was produced by an inline script that was not retained.  This script
re-derives the same point estimates from the raw run files; confidence intervals here are percentile bootstrap (10000
resamples, seed 3700) and may differ slightly from the originals.  Point values are checked against t3b_summary.json."""
import json, glob, numpy as np, sys
def load(v): return [json.load(open(f)) for f in sorted(glob.glob(f'runs_long/long_v{v}_s*.json'))]
rng = np.random.default_rng(3700)
def boot(x):
    x = np.asarray(x, float); m = [rng.choice(x, len(x)).mean() for _ in range(10000)]
    return [float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))]
S = {}
for name, v in (("laminar", "0.20"), ("turbulent", "0.70")):
    R = load(v); lam = [r["lambda"] for r in R]
    d = dict(n=len(R), lambda_mean=float(np.mean(lam)), lambda_ci95=boot(lam), lambda_each=lam)
    for h in (100, 200, 300, 400):
        F = [r[f"F_T{h}"] for r in R]; d[f"F_T{h}_mean"] = float(np.mean(F)); d[f"1-F_T{h}_mean"] = float(np.mean([1 - f for f in F]))
    S[name] = d
S["verdict"] = dict(a_lyapunov=S["turbulent"]["lambda_mean"] > 0 and S["turbulent"]["lambda_mean"] >= 10 * S["laminar"]["lambda_mean"],
                    b_ratio_1_minus_F_T400=S["turbulent"]["1-F_T400_mean"] / S["laminar"]["1-F_T400_mean"])
S["verdict"]["PASS"] = bool(S["verdict"]["a_lyapunov"] and S["verdict"]["b_ratio_1_minus_F_T400"] >= 100)
json.dump(S, open("t3b_summary_rederived.json", "w"), indent=1)
o = json.load(open("t3b_summary.json"))
for arm in ("laminar", "turbulent"):
    for k in ("lambda_mean", "F_T400_mean", "1-F_T400_mean"):
        print(arm, k, "rederived", S[arm][k], "original", o[arm][k], "match", np.isclose(S[arm][k], o[arm][k], rtol=1e-9, atol=0))
print("ratio rederived", S["verdict"]["b_ratio_1_minus_F_T400"], "original", o["verdict"]["b_ratio_1-F_T400"]); print("PASS", S["verdict"]["PASS"])
