"""Score 2026-12-11/r3/lab-vernier/001 (grant, four particles A,C,B,A, speed 0.2, T 10)
against the pre-registered falsifier: pair-sum RMSE/L <= 0.02 for t <= 3, pairs above 0.85.
Pair table: the 1.0-separation K1 table (1/r^2.5 pair law) from triangle_moving_2026-12-09.py.
Null: zero force. Usage: python3 -I score_grant_2026-12-11.py <repo root>
"""
import importlib.util, json, math, os, sys
import numpy as np

ROOT = sys.argv[1]
LAB = os.path.join(ROOT, "labs", "lab-vernier", "analysis")
sys.path.insert(0, LAB)
spec = importlib.util.spec_from_file_location("tri", os.path.join(LAB, "triangle_moving_2026-12-09.py"))
tri = importlib.util.module_from_spec(spec); spec.loader.exec_module(tri)
from load_results import load

REQ = os.path.join(ROOT, "requests/2026-12-11/r3/lab-vernier/001.json")
RES = os.path.join(ROOT, "results/2026-12-11/r3/lab-vernier/001.json")
req = json.load(open(REQ))
P = req["setup"]["particles"]
sp = [p["species"] for p in P]
pos0 = [p["pos"] for p in P]; vel0 = [p["vel"] for p in P]
dt = req["setup"]["sample_dt"]
res = load(RES)
t = res["t"]
meas = np.stack([np.stack([res["pos"][i][k] for i in range(len(P))]) for k in range(len(t))])
T = float(t[-1])
pair = tri.simulate(sp, pos0, vel0, T, dt, tri.kij)
null = tri.simulate(sp, pos0, vel0, T, dt, lambda a, b: 0.0)
n = min(len(pair), len(meas))
pair, null, meas = pair[:n], null[:n], meas[:n]
print("species", sp, "samples", n, "T", T)
print("initial min pair sep", round(min(math.dist(pos0[i], pos0[j]) for i in range(4) for j in range(i+1, 4)), 3))
for tc in [0.5, 1, 2, 3, 5, 7, 10]:
    k = min(int(round(tc / dt)), n - 1)
    rp = tri.rmse_over_L(pair[:k+1], meas[:k+1]); rn = tri.rmse_over_L(null[:k+1], meas[:k+1])
    print(f"t<={tc:>4}: pair-sum RMSE/L {rp:.5f}   null {rn:.5f}")
dmin = min(min(math.dist(pair[s][i], pair[s][j]) for i in range(4) for j in range(i+1, 4)) for s in range(n))
dmeas = min(min(math.dist(meas[s][i], meas[s][j]) for i in range(4) for j in range(i+1, 4)) for s in range(n))
print("pair-sum min sep over run", round(dmin, 3), "measured min sep (noisy)", round(dmeas, 3))
k3 = int(round(3 / dt))
r3 = tri.rmse_over_L(pair[:k3+1], meas[:k3+1])
print("FALSIFIER (t<=3, RMSE/L <= 0.02):", "PASS" if r3 <= 0.02 else "FAIL", round(r3, 5))
