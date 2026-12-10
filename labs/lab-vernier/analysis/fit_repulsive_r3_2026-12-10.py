"""Scan constant K for the repulsive two-body runs at separation 1.0, T 0.6 (round-3 004 AC, 005 BC).
Per-sample RMS (chamber units) of the pair law a = K (x_j - x_i) / r^3.5, over t <= 0.6. Reports the best K and
the residual at the best K, to compare with P-0016 (AC -6.25) and P-0015 (BC -4.32). Stdlib + numpy."""
import json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-vernier/analysis")
from load_results import load
import importlib.util
spec = importlib.util.spec_from_file_location("tri", "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-vernier/analysis/triangle_moving_2026-12-09.py")
tri = importlib.util.module_from_spec(spec); spec.loader.exec_module(tri)
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
for rid, pair in [("004", ("A", "C")), ("005", ("B", "C"))]:
    req = json.load(open(f"{ROOT}/requests/2026-12-09/r3/lab-vernier/{rid}.json"))
    P = req["setup"]["particles"]; res = load(f"{ROOT}/results/2026-12-09/r3/lab-vernier/{rid}.json")
    sp = [p["species"] for p in P]; pos0 = [p["pos"] for p in P]; vel0 = [p["vel"] for p in P]
    dt = req["setup"]["sample_dt"]; T = 0.6
    meas = np.stack([np.stack([res["pos"][i][c] for i in range(2)]) for c in range(len(res["t"]))])
    best = None
    for K in np.arange(-14.0, 0.01, 0.05):
        sim = tri.simulate(sp, pos0, vel0, T, dt, lambda a, b, K=K: K)
        n = min(len(sim), len(meas))
        e = math.sqrt(np.mean(np.sum((sim[:n] - meas[:n]) ** 2, axis=2) / 2.0))
        if best is None or e < best[1]:
            best = (round(float(K), 2), e)
    print(rid, "".join(sp), "best constant K over t<=0.6:", best[0], "RMS/chamber", round(best[1], 4))
