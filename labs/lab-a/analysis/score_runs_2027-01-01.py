"""Score a paper model on lab-a runs. Usage: score_runs_2027-01-01.py MODEL.py DATE/rN/lab-a/NNN [...]
Prints domain checks from the request and RMSE/L (all coords / 10) over full run and t<=2, t<=5."""
import json, math, sys, importlib.util, os
REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("m", sys.argv[1]); m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
for rid in sys.argv[2:]:
    rq = json.load(open(f"{REPO}/requests/{rid}.json"))
    rs = json.load(open(f"{REPO}/results/{rid}.json"))
    parts = rq["setup"]["particles"]
    sp = sorted({p["species"] for p in parts})
    d = [math.dist(parts[i]["pos"], parts[j]["pos"]) for i in range(len(parts)) for j in range(i+1, len(parts))]
    dmin = min(d) if d else float("nan"); dmax = max(d) if d else float("nan")
    try:
        pred = {round(s["t"], 9): s["particles"] for s in m.predict(rq["setup"])}
    except Exception as e:
        print(rid, "PREDICT REFUSED:", e); continue
    acc = {"all": [0.0, 0], "t2": [0.0, 0], "t5": [0.0, 0]}; worst = 0.0; tmax = 0.0
    for s in rs.get("samples", []):
        t = round(s["t"], 9)
        if t not in pred: continue
        tmax = max(tmax, t)
        for q in s["particles"]:
            pp = pred[t][q["id"]]["pos"]
            e2 = sum((pp[k] - q["pos"][k]) ** 2 for k in range(2))
            worst = max(worst, math.sqrt(e2))
            for key, ok in (("all", True), ("t2", t <= 2 + 1e-9), ("t5", t <= 5 + 1e-9)):
                if ok: acc[key][0] += e2; acc[key][1] += 2
    f = lambda key: math.sqrt(acc[key][0] / acc[key][1]) / 10 if acc[key][1] else float("nan")
    print(f"{rid} N={len(parts)} sp={''.join(sp)} dmin={dmin:.3f} dmax={dmax:.2f} T={rq['setup']['duration']} dt={rq['setup']['sample_dt']} "
          f"RMSE/L all={f('all'):.4f} t<=2={f('t2'):.4f} t<=5={f('t5'):.4f} maxdev={worst:.2f} tmax={tmax} cost={rs.get('cost')} status={rs.get('status')}")
