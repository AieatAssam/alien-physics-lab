import math, sys
sys.path.insert(0, sys.argv[1])
import lawlib as lw
DT, T = 0.02, 30.0
times = [round(k * DT, 6) for k in range(1, int(round(T / DT)) + 1)]
for name, pos, vel in [
    ("a", [[4.0, 5.0], [7.0, 5.0]], [[0.0, 0.5], [0.0, -0.5]]),
    ("b", [[4.5, 3.5], [7.5, 6.5]], [[0.3, 0.0], [-0.3, 0.0]]),
    ("c", [[4.0, 4.0], [7.0, 6.0]], [[0.0, 0.0], [0.0, 0.0]]),
]:
    sp = ["A", "C"]
    pred = lw.simulate(pos, vel, sp, times, "flat", 0.004)
    mind = min(math.dist(p[0], p[1]) for p in pred)
    wall = min(min(c, 10 - c) for p in pred for q in p for c in q)
    print(name, "min sep %.3f wall %.3f end sep %.3f" % (mind, wall, math.dist(pred[-1][0], pred[-1][1])))
