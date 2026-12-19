# Design wall-free circular two-body orbits (flat law) for 2026-12-19 round 1.
# Usage: python3 -I design_circular_2026-12-19.py <repo_root>
import sys, math, json
sys.path.insert(0, sys.argv[1] + "/labs/lab-b/analysis")
import lawlib as lw

def circular(species, r, centre=(5.0, 5.0)):
    qq = lw.Q[species] ** 2
    a_mag = qq * lw.K(r) / r ** 2.5 / lw.M[species]   # per-particle attraction
    v = math.sqrt(a_mag * (r / 2.0))                   # each particle at radius r/2
    cx, cy = centre
    pos = [[cx - r / 2, cy], [cx + r / 2, cy]]
    vel = [[0.0, -v], [0.0, v]]
    return pos, vel, v

def check(species_list, pos, vel, T=30.0, dt=0.02):
    times = [k * dt for k in range(int(T / dt) + 1)]
    pred = lw.simulate(pos, vel, species_list, times, "flat", 0.002)
    seps = [math.dist(p[0], p[1]) for p in pred]
    wall = min(min(q[k], 10 - q[k]) for p in pred for q in p for k in range(2))
    return min(seps), max(seps), wall

out = {}
for sp, r in [("B", 3.2), ("A", 3.2)]:
    pos, vel, v = circular(sp, r)
    mn, mx, wall = check([sp, sp], pos, vel)
    print(sp, sp, "r0", r, "v", round(v, 5), "pred sep min/max", round(mn, 3), round(mx, 3), "min wall", round(wall, 3))
    out[sp] = {"pos": pos, "vel": vel, "v": v}
json.dump(out, open(sys.argv[1] + "/out/labs/lab-b/analysis/design_circular_2026-12-19.json", "w"), indent=1)
