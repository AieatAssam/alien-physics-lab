"""Lab-a grant design, 2026-12-22: 5 mixed moving particles, speeds 0.1-0.3, T 3.5, sample_dt 0.01.
Every pair in [5, 9] is impossible in a 10 x 10 box for 5 particles (a random screen of 400 placements found none),
so the design minimises the number of initial pairs below 5 (the K table is measured from 2.5, flat below 5 in the
lab integrator), subject to: all initial pairs >= 3.0, and the pair-sum law's minimum pair separation over the run >= 3.0.
Seeded. Run: python3 -I design_grant_N5_r5_2026-12-22.py"""
import importlib.util, json, math, os, random
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("ta", os.path.join(ROOT, "labs/lab-a/analysis/triple_additivity_2026-12-13.py"))
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
rng = random.Random(20261222 + 7)
SPECIES = ["B", "C", "A", "A", "C"]
best = None; tried = 0
while tried < 600:
    tried += 1
    pts = [[rng.uniform(0.5, 9.5), rng.uniform(0.5, 9.5)] for _ in SPECIES]
    d0 = [math.dist(pts[i], pts[j]) for i in range(5) for j in range(i + 1, 5)]
    if min(d0) < 3.0:
        continue
    n_sub5 = sum(1 for d in d0 if d < 5.0)
    if best is not None and n_sub5 > best[0]:
        continue
    parts = []
    for s, p in zip(SPECIES, pts):
        sp = rng.uniform(0.1, 0.3); th = rng.uniform(0, 2 * math.pi)
        parts.append({"species": s, "pos": [round(p[0], 3), round(p[1], 3)],
                      "vel": [round(sp * math.cos(th), 3), round(sp * math.sin(th), 3)]})
    setup = {"particles": parts, "duration": 3.5, "sample_dt": 0.01}
    out = ta.run({"setup": setup})
    m = min(math.dist(pos[i], pos[j]) for pos in out.values() for i in range(5) for j in range(i + 1, 5))
    if m < 3.0:
        continue
    key = (n_sub5, -m)
    if best is None or key < best[:2] if False else (best is None or (n_sub5, -m) < (best[0], -best[1])):
        best = (n_sub5, m, setup, [round(x, 2) for x in d0])
print("tried", tried)
if best:
    print("pairs below 5 initially:", best[0], "min law pair separation:", round(best[1], 3))
    print("initial pair distances:", best[3])
    print(json.dumps(best[2]))
    json.dump(best[2], open(os.path.join(HERE, "design_grant_N5_r5_2026-12-22.json"), "w"), indent=1)
else:
    print("no design found")
