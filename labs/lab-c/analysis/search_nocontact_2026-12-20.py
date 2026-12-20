"""Random search for an 8-particle, mixed-species, moving layout with no pair closer than 1.5
under the lab's pair law for T 30 (2026-12-20 contact-dominance test). Seeded, reproducible."""
import random, math, importlib.util, sys
spec = importlib.util.spec_from_file_location("dn", "/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-c/analysis/design_nocontact_2026-12-20.py")
dn = importlib.util.module_from_spec(spec); spec.loader.exec_module(dn)
random.seed(20261220)
SP = ["A", "B", "C", "A", "B", "C", "A", "B"]  # all three species present (season.json: A,B,C)
best = []
for trial in range(int(sys.argv[1]) if len(sys.argv) > 1 else 40):
    pts = []
    tries = 0
    while len(pts) < 8 and tries < 20000:
        tries += 1
        x, y = random.uniform(0.8, 9.2), random.uniform(0.8, 9.2)
        if all(math.dist((x, y), (p[1], p[2])) >= 2.5 for p in pts):
            pts.append((SP[len(pts)], x, y))
    if len(pts) < 8: continue
    v = 0.2
    parts = [dn.P(s, round(x, 2), round(y, 2), round(v * (1 if (i % 2) == 0 else -1), 2), 0.0) for i, (s, x, y) in enumerate(pts)]
    d, t, pair = dn.min_sep(parts, 30.0, h=0.004, sample=0.04)
    best.append((d, t, pair, parts))
best.sort(key=lambda z: -z[0])
for d, t, pair, parts in best[:5]:
    print(round(d, 3), t, pair, [(p["species"], p["pos"]) for p in parts])
