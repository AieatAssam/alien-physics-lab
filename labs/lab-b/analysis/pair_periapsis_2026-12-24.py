"""Off-axis sub-1 periapsis candidates for a mixed A-B pair (frozen flat law, lawlib)."""
import math, sys
sys.path.insert(0, sys.argv[1] + "/labs/lab-b/analysis")
import lawlib
times = [round(0.01 * k, 2) for k in range(1, 301)]  # to t=3
for sp in (("A", "B"), ("A", "C"), ("B", "C")):
    for b in (0.4, 0.5, 0.6):
        for v in (0.3, 0.5):
            pos = [[3.0, 5.0 - b / 2], [6.0, 5.0 + b / 2]]
            vel = [[v, 0.0], [-v, 0.0]]
            traj = lawlib.simulate(pos, vel, list(sp), times)
            seps = [math.dist(p[0], p[1]) for p in traj]
            k = seps.index(min(seps))
            first1 = next((times[i] for i, s in enumerate(seps) if s < 1.0), None)
            print(sp, "b", b, "v", v, "min_sep", round(min(seps), 3), "t_min", times[k], "first_sub1", first1)
