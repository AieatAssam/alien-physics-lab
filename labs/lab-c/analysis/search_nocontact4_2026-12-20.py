"""Random search: 4 mixed-species moving particles (all three species present), initial pairs >= 2.5,
score = min pair separation under the lab pair law over T 30."""
import random, math, importlib.util, sys
spec = importlib.util.spec_from_file_location("dn", "/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-c/analysis/design_nocontact_2026-12-20.py")
dn = importlib.util.module_from_spec(spec); spec.loader.exec_module(dn)
speed = float(sys.argv[2]); n = int(sys.argv[1]); seed = int(sys.argv[3])
random.seed(seed)
SPS = [["A", "B", "C", "A"], ["A", "B", "C", "C"], ["A", "C", "B", "B"]]
best = []
for trial in range(n):
    sps = SPS[trial % len(SPS)]
    pts, tries = [], 0
    while len(pts) < 4 and tries < 20000:
        tries += 1
        x, y = random.uniform(0.8, 9.2), random.uniform(0.8, 9.2)
        if all(math.dist((x, y), (p[1], p[2])) >= 2.5 for p in pts):
            pts.append((sps[len(pts)], x, y))
    if len(pts) < 4: continue
    parts = []
    for s, x, y in pts:
        th = random.uniform(0, 2 * math.pi)
        parts.append(dn.P(s, round(x, 2), round(y, 2), round(speed * math.cos(th), 3), round(speed * math.sin(th), 3)))
    d, t, pair = dn.min_sep(parts, 30.0, h=0.004, sample=0.04)
    best.append((d, t, pair, parts))
best.sort(key=lambda z: -z[0])
print("speed", speed, "seed", seed, "top min-sep:", [round(b[0], 3) for b in best[:5]])
d, t, pair, parts = best[0]
print("best", round(d, 3), t, pair, [(p["species"], p["pos"], p["vel"]) for p in parts])
