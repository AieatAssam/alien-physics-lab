"""Score the P-0045 predictor (lab-a, papers/P-0045/model.py) against own in-domain B-B pair runs.
Domain of P-0045: species B only, 1-2 particles, every initial pair separation in [7.0, 8.5].
Error = per-coordinate RMS position error over particles and samples, divided by L = 10 (notebook convention).
Usage: python3 -I review_p0045_2026-12-10.py  (reads results/requests of lab-vernier; imports paper model via importlib)."""
import importlib.util, json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from load_results import load
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p45", f"{ROOT}/papers/P-0045/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

def score(rid_path):
    rq = json.load(open(rid_path.replace("/results/", "/requests/")))
    setup = rq["setup"]
    seps = [math.dist(p["pos"], q["pos"]) for i, p in enumerate(setup["particles"]) for q in setup["particles"][i + 1:]]
    dom = all(6.999 <= s <= 8.501 for s in seps) and all(p["species"] == "B" for p in setup["particles"]) and len(setup["particles"]) <= 2
    try:
        pred = m.predict(setup)
    except ValueError as e:
        return rq["request_id"], seps, dom, f"REFUSED ({e})"
    res = load(rid_path)
    n = min(len(pred), len(res["t"]))
    P = np.array([[pt["pos"] for pt in pred[s]["particles"]] for s in range(n)])
    M = np.stack([np.stack([res["pos"][i][c] for i in range(len(setup["particles"]))]) for c in range(len(res["t"]))])[:n]
    d = P - M
    rmse_L = math.sqrt(np.mean(d ** 2)) / 10.0
    return rq["request_id"], [round(s, 2) for s in seps], dom, f"RMSE/L={rmse_L:.4f} n={n} T={res['t'][n-1]:.2f}"

for rid in ["2026-11-30/r3/lab-vernier/002", "2026-11-30/r3/lab-vernier/007", "2026-11-30/r3/lab-vernier/001", "2026-12-01/r3/lab-vernier/008"]:
    print(*score(f"{ROOT}/results/{rid}.json"))
