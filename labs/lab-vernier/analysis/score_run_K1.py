"""Score one lab-vernier run (requests/<date>/r<round>/lab-vernier/<nnn>.json + results) against the
equal-mass K1 pair-sum table (1/r^2.5 law) from triangle_moving_2026-12-09.py, and the zero-force null.
Reports RMSE/L at several horizons and the first sample where RMSE/L exceeds 0.02.
Usage: python3 -I score_run_K1.py <repo root> <date/round/nnn>   e.g. 2026-12-10/r3/006
"""
import importlib.util, json, math, os, sys
import numpy as np

ROOT, KEY = sys.argv[1], sys.argv[2]
date, rnd, nnn = KEY.split("/")
LAB = os.path.join(ROOT, "labs", "lab-vernier", "analysis")
sys.path.insert(0, LAB)
spec = importlib.util.spec_from_file_location("tri", os.path.join(LAB, "triangle_moving_2026-12-09.py"))
tri = importlib.util.module_from_spec(spec); spec.loader.exec_module(tri)
from load_results import load

req = json.load(open(os.path.join(ROOT, f"requests/{date}/{rnd}/lab-vernier/{nnn}.json")))
P = req["setup"]["particles"]; n = len(P)
sp = [p["species"] for p in P]; pos0 = [p["pos"] for p in P]; vel0 = [p["vel"] for p in P]
dt = req["setup"]["sample_dt"]
res = load(os.path.join(ROOT, f"results/{date}/{rnd}/lab-vernier/{nnn}.json"))
t = res["t"]
meas = np.stack([np.stack([res["pos"][i][k] for i in range(n)]) for k in range(len(t))])
T = float(t[-1])
pair = tri.simulate(sp, pos0, vel0, T, dt, tri.kij)
null = tri.simulate(sp, pos0, vel0, T, dt, lambda a, b: 0.0)
m = min(len(pair), len(meas)); pair, null, meas = pair[:m], null[:m], meas[:m]
e = np.sqrt(np.mean(np.sum((pair - meas) ** 2, axis=2) / 2.0, axis=1)) / tri.L
en = np.sqrt(np.mean(np.sum((null - meas) ** 2, axis=2) / 2.0, axis=1)) / tri.L
print(KEY, "species", "".join(sp), "n", n, "T", T, "dt", dt)
print("initial min pair sep", round(min(math.dist(pos0[i], pos0[j]) for i in range(n) for j in range(i+1, n)), 3))
for tc in [0.25, 0.5, 1, 2, 3, 5, 10, 20, 30]:
    if tc > T + 1e-9: break
    k = min(int(round(tc / dt)), m - 1)
    print(f"t<={tc:>5}: K1 RMSE/L {math.sqrt(np.mean(e[:k+1]**2)):.4f}  (max {e[:k+1].max():.4f})   null {math.sqrt(np.mean(en[:k+1]**2)):.4f}")
bad = np.where(e > 0.02)[0]
print("first sample with K1 RMSE/L > 0.02:", (round(float(t[bad[0]]), 3) if len(bad) else None))
