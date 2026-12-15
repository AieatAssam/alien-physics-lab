"""Random search for mixed bound configurations with flat-law predicted min pair separation >= 2.8 over T30 and wall margin >= 0.3.
Usage: python3 -I design_mixed_orbits_2026-12-15.py <analysis_dir>
"""
import math, random, sys
sys.path.insert(0, sys.argv[1])
import lawlib as lw
T, DT = 30.0, 0.02
times = [round(k * DT, 6) for k in range(1, int(round(T / DT)) + 1)]
rng = random.Random(20261215)
def evaluate(sp, pos, vel):
    pred = lw.simulate(pos, vel, sp, times, "flat", 0.004)
    n = len(sp)
    mind = min(math.dist(p[i], p[j]) for p in pred for i in range(n) for j in range(i + 1, n))
    wall = min(min(c, 10 - c) for p in pred for q in p for c in q)
    disp = max(math.dist(pred[-1][i], pos[i]) for i in range(n))
    return mind, wall, disp
def search(sp, nsamp, label):
    best = None
    n = len(sp)
    for _ in range(nsamp):
        pos = [[rng.uniform(2.0, 8.0), rng.uniform(2.0, 8.0)] for _ in range(n)]
        ok = all(math.dist(pos[i], pos[j]) >= 3.0 for i in range(n) for j in range(i + 1, n))
        if not ok:
            continue
        vel = [[rng.uniform(-0.6, 0.6), rng.uniform(-0.6, 0.6)] for _ in range(n)]
        mind, wall, disp = evaluate(sp, pos, vel)
        if mind >= 2.8 and wall >= 0.3:
            if best is None or disp > best[0]:
                best = (disp, pos, vel, mind, wall)
    print(label, "best:", None if best is None else {"disp": round(best[0], 3), "pos": [[round(a, 3), round(b, 3)] for a, b in best[1]],
          "vel": [[round(a, 3), round(b, 3)] for a, b in best[2]], "predmin": round(best[3], 3), "wall": round(best[4], 3)})
search(["A", "B"], 150, "AB")
search(["A", "B", "C"], 150, "ABC")
