"""Random search: 8 mixed-species particles, random directions at speed s, layouts with all initial
pairs >= 2.5. Score = min pair separation under the lab pair law over T 30 (higher is better)."""
import random, math, importlib.util, sys
spec = importlib.util.spec_from_file_location("dn", "/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-c/analysis/design_nocontact_2026-12-20.py")
dn = importlib.util.module_from_spec(spec); spec.loader.exec_module(dn)
speed = float(sys.argv[2]); n = int(sys.argv[1])
random.seed(int(speed * 1000) + 7)
SP = ["A", "B", "C", "A", "B", "C", "A", "B"]
best = []
for trial in range(n):
    pts, tries = [], 0
    while len(pts) < 8 and tries < 20000:
        tries += 1
        x, y = random.uniform(0.8, 9.2), random.uniform(0.8, 9.2)
        if all(math.dist((x, y), (p[1], p[2])) >= 2.5 for p in pts):
            pts.append((SP[len(pts)], x, y))
    if len(pts) < 8: continue
    parts = []
    for s, x, y in pts:
        th = random.uniform(0, 2 * math.pi)
        parts.append(dn.P(s, round(x, 2), round(y, 2), round(speed * math.cos(th), 3), round(speed * math.sin(th), 3)))
    d, t, pair = dn.min_sep(parts, 30.0, h=0.004, sample=0.04)
    best.append((d, t, pair, parts))
best.sort(key=lambda z: -z[0])
print("speed", speed, "top min-sep:", [round(b[0], 3) for b in best[:5]])
d, t, pair, parts = best[0]
print("best", round(d, 3), t, pair, [(p["species"], p["pos"], p["vel"]) for p in parts])
