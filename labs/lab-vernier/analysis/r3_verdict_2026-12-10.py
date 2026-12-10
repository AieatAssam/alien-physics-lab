"""Verdict for the round-3 batch 2026-12-09/r3/lab-vernier/001-009 (decision tree in NOTEBOOK).
Pre-registered bar: per-particle RMS instantaneous error of the 1.0-table pair-sum model < 0.12 at every
sample (noise floor 0.05-0.08). Also reports the zero-force null. Stdlib + numpy."""
import importlib.util, json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
spec = importlib.util.spec_from_file_location("tri", os.path.join(HERE, "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-vernier/analysis/triangle_moving_2026-12-09.py"))
tri = importlib.util.module_from_spec(spec); spec.loader.exec_module(tri)
from load_results import load

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
DR = "2026-12-09/r3"
NULL = lambda a, b: 0.0
for k in range(1, 10):
    rid = f"{k:03d}"
    req = json.load(open(f"{ROOT}/requests/{DR}/lab-vernier/{rid}.json"))
    P = req["setup"]["particles"]
    res = load(f"{ROOT}/results/{DR}/lab-vernier/{rid}.json")
    sp = [p["species"] for p in P]
    pos0 = [p["pos"] for p in P]; vel0 = [p["vel"] for p in P]
    dt = req["setup"]["sample_dt"]
    T = res["t"][-1]
    meas = np.stack([np.stack([res["pos"][i][c] for i in range(len(P))]) for c in range(len(res["t"]))])
    # per-sample RMS per particle (chamber units)
    def curve(K):
        sim = tri.simulate(sp, pos0, vel0, T, dt, K)
        n = min(len(sim), len(meas))
        return np.sqrt(np.mean(np.sum((sim[:n] - meas[:n]) ** 2, axis=2) / 2.0, axis=1)), n
    e, n = curve(tri.kij)
    e0, _ = curve(NULL)
    worst = float(np.max(e)); tw = float(res["t"][int(np.argmax(e))])
    at = lambda tc: round(float(e[min(int(round(tc / dt)), n - 1)]), 3)
    print(f"{rid} {''.join(sp)} sep0={math.dist(pos0[0], pos0[1]):.3f} T={T:.2f} "
          f"table@0.25={at(0.25)} @0.5={at(0.5)} @end={round(float(e[n-1]),3)} max={worst:.3f}@t{tw:.2f} "
          f"null_max={float(np.max(e0)):.3f} PASS={worst < 0.12}")
