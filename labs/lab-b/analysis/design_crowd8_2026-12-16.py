"""Candidate grant setup: 8 mixed particles on the 3x3 grid minus the centre (spacing 3.5, all pairs >= 3.5),
with small tangential velocities. Checks the flat-law predicted min pair separation over T30 (no core needed if >= 2.5).
Usage: python3 -I design_crowd8_2026-12-16.py <analysis_dir> [speed] [H]"""
import sys, math, json
sys.path.insert(0, sys.argv[1])
import lawlib as lw
speed = float(sys.argv[2]) if len(sys.argv) > 2 else 0.3
H = float(sys.argv[3]) if len(sys.argv) > 3 else 0.01
ring = [(1.5, 1.5), (5.0, 1.5), (8.5, 1.5), (8.5, 5.0), (8.5, 8.5), (5.0, 8.5), (1.5, 8.5), (1.5, 5.0)]
species = ["A", "B", "C", "A", "B", "C", "A", "B"]
vels = []
for (x, y) in ring:
    dx, dy = x - 5.0, y - 5.0
    r = math.hypot(dx, dy)
    vels.append([-dy / r * speed, dx / r * speed])  # counter-clockwise tangential
times = [i * 0.1 for i in range(1, 301)]
pred = lw.simulate([list(p) for p in ring], vels, species, times, "flat", H)
mind = min(min(math.dist(p[a], p[b]) for a in range(8) for b in range(a + 1, 8)) for p in pred)
disp = max(math.dist(ring[i], pred[-1][i]) for i in range(8))
print("speed %.2f H %.3f: min pred sep over T30 = %.3f ; max displacement at T30 = %.2f" % (speed, H, mind, disp))
