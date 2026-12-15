"""Design bound-orbit tests for the flat pair law (P-0037 K table, no core) with predicted min separation >= 2.8 over T30.
Usage: python3 -I design_orbits_2026-12-15.py <analysis_dir>
Symmetric pair about (5,5): x = 5 -+ r0/2, velocities tangential, opposite. Same-species pairs only.
"""
import math, sys
sys.path.insert(0, sys.argv[1])
import lawlib as lw
T, DT = 30.0, 0.02
times = [round(k * DT, 6) for k in range(1, int(round(T / DT)) + 1)]
def run(sp, r0, v):
    pos = [[5 - r0 / 2, 5.0], [5 + r0 / 2, 5.0]]
    vel = [[0.0, -v], [0.0, v]]
    pred = lw.simulate(pos, vel, sp, times, "flat", 0.004)
    mind = min(math.dist(p[0], p[1]) for p in pred)
    maxd = max(math.dist(p[0], p[1]) for p in pred)
    mind_all = min(min(p[0][0], p[0][1], 10 - p[0][0], 10 - p[0][1], p[1][0], p[1][1], 10 - p[1][0], 10 - p[1][1]) for p in pred)
    return mind, maxd, mind_all
for sp in (["A", "A"], ["C", "C"], ["B", "B"]):
    print("species", sp)
    best = []
    for r0 in (5.0, 6.0, 7.0, 8.0):
        for v in (0.2, 0.3, 0.4, 0.5, 0.6, 0.8):
            mind, maxd, wall = run(sp, r0, v)
            if mind >= 2.8 and wall >= 0.3:
                best.append((maxd - mind, r0, v, mind, maxd, wall))
            print("  r0=%.1f v=%.1f  predmin=%.2f predmax=%.2f wall_margin=%.2f" % (r0, v, mind, maxd, wall))
    print("  candidates (spread, r0, v, min, max, wall):", sorted(best, reverse=True)[:3])
