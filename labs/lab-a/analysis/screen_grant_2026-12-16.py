"""Screen a 4-particle mixed grant design (B, B, A, C) with the lab-a N-body pair-sum law.
Reports min/max pair separation and boundary contact over T 30 for a few tangential speeds."""
import importlib.util, math, sys
spec = importlib.util.spec_from_file_location("ta", "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis/triple_additivity_2026-12-13.py")
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
def setup(v):
    # ring of radius 4 about (5,5); tangential speed v (counter-clockwise)
    pos = [(9.0, 5.0), (5.0, 9.0), (1.0, 5.0), (5.0, 1.0)]
    vel = [(0.0, v), (-v, 0.0), (0.0, -v), (v, 0.0)]
    sp = ["B", "A", "B", "C"]
    return {"setup": {"particles": [{"species": s, "pos": list(p), "vel": list(q)} for s, p, q in zip(sp, pos, vel)],
                      "duration": 30.0, "sample_dt": 0.05}}
for v in [0.0, 0.2, 0.3, 0.4, 0.5]:
    req = setup(v)
    law = ta.run(req)
    seps = []; walls = 0
    ts = sorted(law)
    for t in ts:
        P = law[t]
        for i in range(4):
            for j in range(i + 1, 4):
                seps.append(math.dist(P[i], P[j]))
    mn, mx = min(seps), max(seps)
    # samples where any particle sits within 0.05 of a wall (sign of wall-bounce regime)
    walls = sum(1 for t in ts for p in law[t] if min(p[0], p[1], 10 - p[0], 10 - p[1]) < 0.05)
    print(f"v={v:.2f}  min sep {mn:.2f}  max sep {mx:.2f}  wall-contact samples {walls}")
