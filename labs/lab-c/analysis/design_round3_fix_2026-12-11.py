# Replacement designs 003 and 005 (r3). Search tracks the minimum pair separation at EVERY
# integration step (h=0.002, RK4, pair-summed P-0036 law), not on a coarse sample grid.
# Accept only if initial pair distances are in [4,7] and the tracked minimum is >= 2.5.
# Usage: python3 design_round3_fix_2026-12-11.py <repo_root>
import sys, os, json, math, itertools
ROOT = sys.argv[1]
sys.argv = [sys.argv[0], ROOT]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import design_round3_2026_12_11 as D  # reuses accel/K tables and constants

def run_min(pos, vel, sp, T, h=0.002):
    t = 0.0; mn = 1e9
    n = len(sp)
    while t < T - 1e-12:
        dt = min(h, T - t)
        pos, vel = D.step(pos, vel, dt, sp)
        t += dt
        for i, j in itertools.combinations(range(n), 2):
            mn = min(mn, math.dist(pos[i], pos[j]))
    return mn

specs = [
    dict(id="003", species=["A", "B", "C", "A"], T=30.0, speed=0.3, seed=13),
    dict(id="005", species=["A", "B", "C", "C"], T=20.0, speed=1.0, seed=15),
]
for d in specs:
    rng = np.random.default_rng(d["seed"])
    n = len(d["species"])
    found = None
    for k in range(60):
        # rotated square of side 4.5 (pairwise distances 4.5 and 6.36), random centre and rotation
        th = rng.uniform(0, 2*math.pi); cx, cy = rng.uniform(3.5, 6.5, 2)
        base = np.array([[-2.25, -2.25], [2.25, -2.25], [2.25, 2.25], [-2.25, 2.25]])[:n]
        R = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
        pos = base @ R.T + np.array([cx, cy])
        ang = rng.uniform(0, 2*math.pi, n)
        vel = np.stack([d["speed"]*np.cos(ang), d["speed"]*np.sin(ang)], 1)
        dists = [math.dist(pos[i], pos[j]) for i, j in itertools.combinations(range(n), 2)]
        if min(dists) < 4.0 or max(dists) > 7.0:
            continue
        mn = run_min(pos.copy(), vel.copy(), d["species"], d["T"])
        print(d["id"], "try", k, "tracked min sep", round(mn, 3), flush=True)
        if mn >= 2.5:
            found = (pos, vel, mn)
            break
    if found is None:
        print(d["id"], "NO ACCEPTABLE CANDIDATE in 200 tries", flush=True)
        continue
    pos, vel, mn = found
    setup = {"particles": [{"species": s, "pos": [round(float(x), 4), round(float(y), 4)],
                            "vel": [round(float(a), 4), round(float(b), 4)]}
                           for s, (x, y), (a, b) in zip(d["species"], pos, vel)],
             "duration": d["T"], "sample_dt": 0.02}
    outdir = os.path.join(ROOT, "requests", "2026-12-11", "r3", "lab-c")
    os.makedirs(outdir, exist_ok=True)
    purpose = {
        "003": "Four particles A,B,C,A at speed 0.3 each, random positions, T30. Includes one same-species A-A pair inside a mixed crowd (r1/004: A-A at separation 5 failed by t 10 at speed 0.8). Pairwise initial distances in [4, 7]; tracked closest approach of every pair >= 2.5 at every integration step. Falsifier: full-run tracker RMSE/L above 0.012.",
        "005": "Four mixed particles A,B,C,C at speed 1.0 each, random positions, T20. Speed step from 001 (0.6) at shorter duration; tests crowd error growth with speed. Pairwise initial distances in [4, 7]; tracked closest approach of every pair >= 2.5. Falsifier: full-run tracker RMSE/L above 0.012.",
    }[d["id"]]
    req = {"request_id": f"2026-12-11/r3/lab-c/{d['id']}", "lab": "lab-c", "account": "research",
           "purpose": purpose, "setup": setup, "instruments": ["tracker"]}
    json.dump(req, open(os.path.join(outdir, d["id"] + ".json"), "w"), indent=2)
    print(d["id"], "WRITTEN tracked min sep", round(mn, 3), flush=True)
