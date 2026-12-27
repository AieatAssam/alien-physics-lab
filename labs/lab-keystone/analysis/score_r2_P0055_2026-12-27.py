"""Score round-2 runs 2026-12-26/r2/lab-keystone/001-003 against P-0055 predict(). RMSE/L over tracker, L=10."""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p55", os.path.join(ROOT, "papers/P-0055/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

def rmse(pred, meas, tmax=None):
    pm = {round(s["t"], 6): s for s in pred}
    se = 0.0; n = 0
    for s in meas:
        t = round(s["t"], 6)
        if tmax is not None and t > tmax + 1e-9: continue
        if t not in pm: continue
        for a, b in zip(s["particles"], pm[t]["particles"]):
            se += (a["pos"][0]-b["pos"][0])**2 + (a["pos"][1]-b["pos"][1])**2; n += 1
    return math.sqrt(se/(2*n))/10.0

def min_sep(samples):
    best = (1e9, None)
    for s in samples:
        ps = s["particles"]
        for i in range(len(ps)):
            for j in range(i+1, len(ps)):
                d = math.dist(ps[i]["pos"], ps[j]["pos"])
                if d < best[0]: best = (d, s["t"])
    return best

for i in ("001", "002", "003"):
    rq = json.load(open(os.path.join(ROOT, f"requests/2026-12-26/r2/lab-keystone/{i}.json")))
    rs = json.load(open(os.path.join(ROOT, f"results/2026-12-26/r2/lab-keystone/{i}.json")))
    try:
        pred = m.predict(rq["setup"])
    except Exception as e:
        print(i, "REFUSED", repr(e)); continue
    ms, mt = min_sep(rs["samples"])
    print(f"{i} N={len(rq['setup']['particles'])} T={rq['setup']['duration']} full={rmse(pred, rs['samples']):.4f} t<=2={rmse(pred, rs['samples'], 2.0):.4f} minsep={ms:.3f} at t={mt} events={len(rs.get('events',[]))} budget={rs.get('budget_remaining')}")
