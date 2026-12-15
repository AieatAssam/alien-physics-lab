"""Predicted separation/wall stats (flat law, T30) for the three round-3 designs.
Usage: python3 -I check_design_2026-12-15.py <analysis_dir>
"""
import math, sys
sys.path.insert(0, sys.argv[1])
import lawlib as lw
DT, T = 0.02, 30.0
times = [round(k * DT, 6) for k in range(1, int(round(T / DT)) + 1)]
designs = {
 "001_AA_orbit": (["A", "A"], [[1.5, 5.0], [8.5, 5.0]], [[0.0, -0.6], [0.0, 0.6]]),
 "002_BB_orbit": (["B", "B"], [[1.0, 5.0], [9.0, 5.0]], [[0.0, -0.3], [0.0, 0.3]]),
 "003_AC_close": (["A", "C"], [[3.5, 5.0], [6.5, 5.0]], [[0.6, 0.0], [-0.6, 0.0]]),
}
for name, (sp, pos, vel) in designs.items():
    pred = lw.simulate(pos, vel, sp, times, "flat", 0.004)
    mind = min(math.dist(p[0], p[1]) for p in pred)
    wall = min(min(c, 10 - c) for p in pred for q in p for c in q)
    print("%s predicted min sep %.3f, min wall distance %.3f, end sep %.3f" % (name, mind, wall, math.dist(pred[-1][0], pred[-1][1])))
