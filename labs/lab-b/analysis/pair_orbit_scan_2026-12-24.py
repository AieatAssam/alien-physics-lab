"""Perpendicular-velocity A-B pairs: find periapsis in [0.5, 1.0] (frozen flat law, lawlib)."""
import math, sys
sys.path.insert(0, sys.argv[1] + "/labs/lab-b/analysis")
import lawlib
times = [round(0.01 * k, 2) for k in range(1, 601)]  # to t=6
for sp in (("A", "B"), ("A", "A"), ("B", "C")):
    for d in (3.0, 4.0):
        for vt in (0.4, 0.6, 0.8):
            pos = [[5.0 - d / 2, 5.0], [5.0 + d / 2, 5.0]]
            vel = [[0.0, -vt], [0.0, vt]]
            traj = lawlib.simulate(pos, vel, list(sp), times)
            seps = [math.dist(p[0], p[1]) for p in traj]
            k = seps.index(min(seps))
            print(sp, "d", d, "vt", vt, "periapsis", round(seps[k], 3), "t", times[k], "max_sep", round(max(seps), 2))
