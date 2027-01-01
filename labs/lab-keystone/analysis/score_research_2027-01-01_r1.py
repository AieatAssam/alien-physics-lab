"""Score research 2027-01-01/r1/lab-keystone/004-010 against P-0060 predict() (same law as P-0057)."""
import importlib.util, json, math, sys
from pathlib import Path
REPO = Path("/home/runner/work/alien-physics-lab/alien-physics-lab")
sys.path.insert(0, str(REPO / "tools"))
from editor import traj_error
spec = importlib.util.spec_from_file_location("p0060", REPO / "papers/P-0060/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
L = 10.0
for n in ["004","005","006","007","008","009","010"]:
    rid = f"2027-01-01/r1/lab-keystone/{n}"
    req = json.loads((REPO / "requests" / f"{rid}.json").read_text())
    res = json.loads((REPO / "results" / f"{rid}.json").read_text())
    pts = [p["pos"] for p in req["setup"]["particles"]]
    seps = [math.dist(pts[i], pts[j]) for i in range(len(pts)) for j in range(i+1, len(pts))]
    pred = m.predict(req["setup"])
    def sub(t):
        return traj_error(pred, [s for s in res["samples"] if s["t"] <= t + 1e-9], L)
    print(rid, f"N={len(pts)} min_sep={min(seps):.2f} full={traj_error(pred, res['samples'], L):.4f} t<=2={sub(2):.4f} t<=10={sub(10):.4f} status={res.get('status')} cost={res.get('cost')}")
