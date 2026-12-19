# Centred mixed trio, equilateral side 4, tangential speed 0.5, flat law prediction.
# Usage: python3 -I design_trio_2026-12-19.py <repo_root>
import sys, math, json
sys.path.insert(0, sys.argv[1] + "/labs/lab-b/analysis")
import lawlib as lw
side, sp_t, c = 4.0, 0.5, (5.0, 5.0)
R = side / math.sqrt(3)
pos, vel, spec = [], [], ["A", "B", "C"]
for k in range(3):
    th = math.pi / 2 + 2 * math.pi * k / 3
    ux, uy = math.cos(th), math.sin(th)
    pos.append([c[0] + R * ux, c[1] + R * uy])
    vel.append([-sp_t * uy, sp_t * ux])   # counterclockwise tangential
times = [0.02 * k for k in range(1501)]
pred = lw.simulate(pos, vel, spec, times, "flat", 0.002)
mins = min(min(math.dist(p[a], p[b]) for a in range(3) for b in range(a + 1, 3)) for p in pred)
maxs = max(max(math.dist(p[a], p[b]) for a in range(3) for b in range(a + 1, 3)) for p in pred)
wall = min(min(q[k], 10 - q[k]) for p in pred for q in p for k in range(2))
print("pos", [[round(x, 4) for x in p] for p in pos])
print("vel", [[round(x, 4) for x in v] for v in vel])
print("pred min sep %.3f max sep %.3f min wall %.3f over T30" % (mins, maxs, wall))
