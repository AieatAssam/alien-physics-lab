import json, math, sys
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-a/analysis")
import sim2
BASE = "/home/runner/work/alien-physics-lab/alien-physics-lab"
def trunc_score(req, res, p, tmax):
    setup = dict(req["setup"]); 
    samples = [s for s in res["samples"] if s["t"] <= tmax + 1e-9]
    setup["_samples"] = samples
    pred = sim2.predict(setup, p)
    se=n=0
    for s in samples:
        t=round(s["t"],9)
        if t not in pred: continue
        for q in s["particles"]:
            for k in range(2):
                se += (pred[t][q["id"]][k]-q["pos"][k])**2; n+=1
    return math.sqrt(se/n)/10 if n else float("nan")
p = {"mode":"H1","c_att":1.0,"c_rep":1.0}
for i in range(1,12):
    rid=f"{i:03d}"
    req=json.load(open(f"{BASE}/requests/2026-12-26/r1/lab-a/{rid}.json"))
    res=json.load(open(f"{BASE}/results/2026-12-26/r1/lab-a/{rid}.json"))
    parts=req["setup"]["particles"]
    desc=" ".join(f"{q['species']}({q['pos'][0]:.2f},{q['pos'][1]:.2f})v({q['vel'][0]:.2f},{q['vel'][1]:.2f})" for q in parts)
    T=req["setup"]["duration"]; dt=req["setup"]["sample_dt"]
    scores=[trunc_score(req,res,p,t) for t in (0.1,0.3,0.5,1.0,T)]
    print(rid, f"T={T} dt={dt} cost={res.get('cost')} n={len(parts)}", " ".join(f"{s:.4f}" for s in scores))
    print("   ", desc[:400])
    print("   ", req["purpose"][:200])
