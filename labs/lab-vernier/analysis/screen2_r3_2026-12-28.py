# Second screen: 4-body interior layouts, spectators at rest far from the A-C pair (frozen charge-mass model).
import importlib.util, math, sys, itertools
spec = importlib.util.spec_from_file_location("cm", sys.argv[1] + "/labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py")
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)

def run(parts, T, dt):
    setup = dict(particles=[{"species": s, "pos": p, "vel": v} for s, p, v in parts], duration=T, sample_dt=dt)
    out = cm.predict(setup)
    pair_min, spec_min, wall, sub1_t, first_sub1_pair = 1e9, 1e9, 1e9, None, None
    n = len(parts)
    for smp in out:
        P = smp["particles"]
        for i in range(n):
            x, y = P[i]["pos"]
            wall = min(wall, x, y, 10 - x, 10 - y)
            for j in range(i + 1, n):
                r = math.dist(P[i]["pos"], P[j]["pos"])
                if (i, j) == (0, 1):
                    pair_min = min(pair_min, r)
                    if r < 1.0 and sub1_t is None:
                        sub1_t = smp["t"]
                else:
                    spec_min = min(spec_min, r)
    return pair_min, spec_min, wall, sub1_t

res = []
for s, d in itertools.product([0.8, 1.0, 1.2], [1.6, 2.0]):
    cx, cy = 5.0, 5.0
    for sp4, p4 in [(("B", [2.0, 8.0], [0.0, 0.0]), ("C", [8.0, 2.0], [0.0, 0.0])),
                    (("B", [8.0, 8.0], [0.0, 0.0]), ("C", [2.0, 2.0], [0.0, 0.0]))]:
        parts = [("A", [cx - d/2, cy], [s, 0.0]), ("C", [cx + d/2, cy], [-s, 0.0]), sp4, p4]
        pm, sm, w, t1 = run(parts, 2.0, 0.001)
        res.append((s, d, sp4[1], pm, sm, w, t1))
        print(f"s{s} d{d} spec-start {sp4[1][0]}{sp4[1][1]}: pair_min {pm:6.3f} spec_min {sm:6.3f} wall {w:6.3f} first_sub1 {t1}")
