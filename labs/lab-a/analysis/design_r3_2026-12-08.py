"""Round-3 design screen (lab-a, 2026-12-08). Uses the P-0044 integrator (predict path) to screen candidate
moving configurations at T=30 BEFORE any request is filed. Judge checks only species, N and initial r_range,
so the screen is about whether the law stays in its tested region (min pair separation >= 5.2) and whether
the run discriminates the law from the zero-K null.

Run: python3 -I labs/lab-a/analysis/design_r3_2026-12-08.py
"""
import importlib.util, math, os, json
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p44", os.path.join(ROOT, "papers/P-0044/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
L = 10.0; T = 30.0; DT = 0.05

def integrate(species, pos, vel, k_tab=None):
    if k_tab is not None:
        m.K_TAB = k_tab
    n = int(round(T / DT)); t = 0.0; out = []; mins = 1e9; maxs = 0.0
    for i in range(n + 1):
        target = round(i * DT, 9)
        while t < target - 1e-12:
            h = min(m.H, target - t)
            pos, vel = m._step(pos, vel, species, h); t += h
        t = target
        out.append([list(p) for p in pos])
        for a in range(len(pos)):
            for b in range(a + 1, len(pos)):
                d = math.dist(pos[a], pos[b]); mins = min(mins, d); maxs = max(maxs, d)
    m.K_TAB = (17.834, 16.617, 15.121, 13.432, 11.624)
    return out, mins, maxs

def tangential(pos, centre, s):
    vs = []
    for x, y in pos:
        rx, ry = x - centre[0], y - centre[1]
        r = math.hypot(rx, ry)
        vs.append([-ry / r * s, rx / r * s])
    return vs

def scan(name, species, pos, speeds):
    print(name)
    cx = sum(p[0] for p in pos) / len(pos); cy = sum(p[1] for p in pos) / len(pos)
    for s in speeds:
        _, mn, mx = integrate(species, [list(p) for p in pos], tangential(pos, (cx, cy), s))
        print(f"  speed {s:.2f}: min pair sep {mn:.3f}  max {mx:.3f}")

if __name__ == "__main__":
    # A-B-B equilateral triangle, side 6 (circumradius 6/sqrt3)
    R = 6 / math.sqrt(3); c = (5.0, 5.0)
    tri = [[c[0], c[1] + R], [c[0] - 3, c[1] - math.sqrt(3)*3/ math.sqrt(3)*math.sqrt(3)/math.sqrt(3)*math.sqrt(3)*0 + c[1]*0 + (c[1]-R/2*1)*0 + (c[1]-R/2)], [c[0] + 3, c[1] - R/2]]
    tri = [[c[0], c[1] + R], [c[0] - 3.0, c[1] - R / 2], [c[0] + 3.0, c[1] - R / 2]]
    print("triangle sides:", [round(math.dist(tri[i], tri[j]), 4) for i, j in [(0,1),(0,2),(1,2)]])
    speeds = [0.0, 0.3, 0.6, 0.9, 1.2]
    scan("ABB trio", ["A", "B", "B"], tri, speeds)
    scan("ABC trio", ["A", "B", "C"], tri, speeds)
    # square side 6.3 (pairwise 6.3 and 8.92), corners about (5,5)
    h = 6.3 / 2
    sq = [[5 - h, 5 - h], [5 + h, 5 - h], [5 + h, 5 + h], [5 - h, 5 + h]]
    print("square distances:", sorted(set(round(math.dist(sq[i], sq[j]), 3) for i in range(4) for j in range(i+1, 4))))
    scan("ABCB square", ["A", "B", "C", "B"], sq, [0.0, 0.3, 0.6, 0.9])
    scan("AABB square", ["A", "A", "B", "B"], sq, [0.0, 0.3, 0.6, 0.9])
