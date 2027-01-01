import importlib.util, json, math, sys
from pathlib import Path
REPO = Path("/home/runner/work/alien-physics-lab/alien-physics-lab")
sys.path.insert(0, str(REPO / "tools"))
from editor import traj_error
spec = importlib.util.spec_from_file_location("p0059", REPO / "papers/P-0059/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
L = 10.0
for n in ["001","002","003"]:
    rid = f"2027-01-01/r2/lab-keystone/{n}"
    req = json.loads((REPO / "requests" / f"{rid}.json").read_text())
    res = json.loads((REPO / "results" / f"{rid}.json").read_text())
    pts = [p["pos"] for p in req["setup"]["particles"]]
    seps = [math.dist(pts[i], pts[j]) for i in range(len(pts)) for j in range(i+1, len(pts))]
    try:
        pred = m.predict(req["setup"])
    except Exception as e:
        print(rid, "PREDICT ERROR", e); continue
    def sub(t):
        return traj_error(pred, [s for s in res["samples"] if s["t"] <= t + 1e-9], L)
    # min true separation over the run
    mins = min(math.dist(a["pos"], b["pos"]) for s in res["samples"] for i,a in enumerate(s["particles"]) for b in s["particles"][i+1:])
    print(rid, f"N={len(pts)} minInit={min(seps):.3f} maxInit={max(seps):.3f} full={traj_error(pred, res['samples'], L):.4f} t<=2={sub(2):.4f} t<=10={sub(10):.4f} trueMinSep={mins:.3f} status={res.get('status')} cost={res.get('cost')}")
