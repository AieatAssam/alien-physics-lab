# Screen a fourth particle added to the filed grant layout (T 1.0), frozen charge-mass model.
# Criteria: walls clear (>= 1.0) over T 1.0; fourth particle >= 2.0 from all others at all times; pair min unchanged (~0.81).
import importlib.util, math, sys, itertools
spec = importlib.util.spec_from_file_location("cm", sys.argv[1] + "/labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py")
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)
base = [("A", [4.2, 4.6], [2.5, 0.0]), ("C", [5.8, 4.6], [-2.5, 0.0]), ("B", [5.0, 8.0], [0.0, -0.3])]

def evaluate(parts):
    setup = dict(particles=[{"species": s, "pos": p, "vel": v} for s, p, v in parts], duration=1.0, sample_dt=0.0005)
    out = cm.predict(setup)
    n = len(parts)
    wall, pair_min, four_min = 1e9, 1e9, 1e9
    for smp in out:
        P = smp["particles"]
        for i in range(n):
            x, y = P[i]["pos"]
            wall = min(wall, x, y, 10 - x, 10 - y)
        pair_min = min(pair_min, math.dist(P[0]["pos"], P[1]["pos"]))
        for j in range(n - 1):
            four_min = min(four_min, math.dist(P[n - 1]["pos"], P[j]["pos"]))
    return pair_min, four_min, wall

rows = []
for sp, x, y in itertools.product(["A", "B", "C"], [1.0, 2.0, 8.0, 9.0], [1.0, 2.0, 8.0, 9.0]):
    parts = base + [(sp, [x, y], [0.0, 0.0])]
    pm, fm, w = evaluate(parts)
    if w >= 1.0 and fm >= 2.0:
        rows.append((round(fm, 3), round(w, 3), sp, x, y, round(pm, 3)))
for r in sorted(rows, reverse=True)[:12]:
    print(r)
print("n_pass", len(rows))
