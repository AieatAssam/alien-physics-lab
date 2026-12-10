"""Score P-0045 (papers/P-0045/model.py) on lab-vernier B-B runs: 2026-11-30/r3 002,007 and 2026-12-10/r1 011-016.
Error = RMS per-coordinate position error over particles and samples / L (L=10). Domain: species B, <=2 particles, all pair seps in [7.0,8.5].
Run: python3 -I review_p0045_r1_2026-12-10.py"""
import importlib.util, json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from load_results import load
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p45", f"{ROOT}/papers/P-0045/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
RIDS = ["2026-11-30/r3/lab-vernier/002", "2026-11-30/r3/lab-vernier/007"] + [f"2026-12-10/r1/lab-vernier/{i:03d}" for i in range(11, 17)]
for rid in RIDS:
    p = f"{ROOT}/results/{rid}.json"
    rq = json.load(open(p.replace("/results/", "/requests/")))
    setup = rq["setup"]
    seps = [math.dist(a["pos"], b["pos"]) for i, a in enumerate(setup["particles"]) for b in setup["particles"][i+1:]]
    dom = all(6.999 <= s <= 8.501 for s in seps) and all(a["species"] == "B" for a in setup["particles"]) and len(setup["particles"]) <= 2
    try:
        pred = m.predict(setup)
    except ValueError as e:
        print(rid, [round(s, 2) for s in seps], dom, f"REFUSED ({e})"); continue
    res = load(p)
    n = min(len(pred), len(res["t"]))
    P = np.array([[pt["pos"] for pt in pred[s]["particles"]] for s in range(n)])
    M = np.stack([np.stack([res["pos"][i][c] for i in range(len(setup["particles"]))]) for c in range(len(res["t"]))])[:n]
    rmse_L = math.sqrt(np.mean((P - M) ** 2)) / 10.0
    print(rid, [round(s, 2) for s in seps], "in_domain" if dom else "OUT", f"RMSE/L={rmse_L:.4f} n={n} T={res['t'][n-1]:.2f}")
