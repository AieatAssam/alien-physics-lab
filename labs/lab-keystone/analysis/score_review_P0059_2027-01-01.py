"""Score review runs 2027-01-01/r1/lab-keystone/001-003 against P-0059 predict() (lab-b model, unchanged)."""
import importlib.util, json, math, sys
from pathlib import Path

REPO = Path("/home/runner/work/alien-physics-lab/alien-physics-lab")
sys.path.insert(0, str(REPO / "tools"))
from editor import traj_error  # official metric

spec = importlib.util.spec_from_file_location("p0059", REPO / "papers/P-0059/model.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

L = 10.0
for n in ["001", "002", "003"]:
    rid = f"2027-01-01/r1/lab-keystone/{n}"
    req = json.loads((REPO / "requests" / f"{rid}.json").read_text())
    res = json.loads((REPO / "results" / f"{rid}.json").read_text())
    parts = req["setup"]["particles"]
    pts = [p["pos"] for p in parts]
    seps = [math.dist(pts[i], pts[j]) for i in range(len(pts)) for j in range(i + 1, len(pts))]
    species_ok = all(p["species"] in "ABC" for p in parts)
    in_dom = species_ok and 1 <= len(parts) <= 8 and min(seps) >= 1.0 and max(seps) <= 9.0
    pred = m.predict(req["setup"])
    err = traj_error(pred, res["samples"], L)
    # early error and per-time profile
    def sub_err(tmax):
        sub = [s for s in res["samples"] if s["t"] <= tmax + 1e-9]
        return traj_error(pred, sub, L)
    print(rid, f"N={len(parts)}", f"min_sep={min(seps):.3f}", f"max_sep={max(seps):.3f}",
          f"in_domain={in_dom}", f"full={err:.4f}", f"t<=2={sub_err(2):.4f}", f"t<=10={sub_err(10):.4f}",
          f"status={res.get('status')}", f"cost={res.get('cost')}", f"budget_rem={res.get('budget_remaining')}")
    # per-particle max displacement over time
    table = {round(s['t'], 9): {p['id']: p['pos'] for p in s['particles']} for s in pred}
    worst = 0.0
    for s in res["samples"]:
        row = table.get(round(s['t'], 9), {})
        for p in s['particles']:
            q = row.get(p['id'])
            if q:
                worst = max(worst, math.dist(q, p['pos']) / L)
    print("   max single-particle error / L:", round(worst, 4))
