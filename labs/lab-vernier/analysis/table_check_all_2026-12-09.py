"""Free diagnostic: run the 1.0-table pair-sum law on every own result (lab-vernier)
whose request has 2-3 particles, and report RMSE (in chamber units) over time windows.
Uses design initial conditions and request velocities. Stdlib + numpy."""
import glob, json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
spec = importlib.util.spec_from_file_location("tri", os.path.join(os.path.dirname(os.path.abspath(__file__)), "triangle_moving_2026-12-09.py"))
tri = importlib.util.module_from_spec(spec); spec.loader.exec_module(tri)
from load_results import load

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
rows = []
for rp in sorted(glob.glob(f"{ROOT}/results/*/*/lab-vernier/*.json")):
    date_round = rp.split("/results/")[1].split("/lab-vernier")[0]
    rq = f"{ROOT}/requests/{date_round}/lab-vernier/{os.path.basename(rp)}"
    if not os.path.exists(rq):
        continue
    req = json.load(open(rq))
    P = req["setup"]["particles"]
    if not (2 <= len(P) <= 3):
        continue
    try:
        res = load(rp)
    except Exception:
        continue
    if res["t"][-1] < 0.9:
        continue
    sp = [p["species"] for p in P]
    pos0 = [p["pos"] for p in P]; vel0 = [p["vel"] for p in P]
    dt = req["setup"]["sample_dt"]
    T = min(res["t"][-1], 10.0)
    meas = np.stack([np.stack([res["pos"][i][k] for i in range(len(P))]) for k in range(len(res["t"]))])
    sim = tri.simulate(sp, pos0, vel0, T, dt, tri.kij)
    n = min(len(sim), len(meas))
    e = np.sqrt(np.mean(np.sum((sim[:n] - meas[:n]) ** 2, axis=2) / 2.0, axis=1))
    def at(tc):
        k = int(round(tc / dt))
        return round(float(e[min(k, n - 1)]), 3)
    sep0 = round(math.dist(pos0[0], pos0[1]), 2)
    rows.append((date_round, os.path.basename(rp)[:3], "".join(sp), sep0, T, at(0.25), at(0.5), at(1.0), at(T)))
for r in rows:
    print(r)
