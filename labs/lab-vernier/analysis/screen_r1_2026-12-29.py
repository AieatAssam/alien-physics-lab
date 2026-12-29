"""Screen candidate layouts for 2026-12-29 with the frozen charge-mass model (read-only on the repo).
Run: python3 -I screen_r1_2026-12-29.py <repo_root>
Reports: min A-C separation, number of A-C sub-1 approaches, min separation of every other pair,
min wall clearance, and whether the frozen model's sub-2 A-B approach occurs (A-B kept >= 2.5 is the design rule).
"""
import importlib.util, math, sys
spec = importlib.util.spec_from_file_location("cm", sys.argv[1] + "/labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py")
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)

CANDS = {
 "D1 A-C rest sep1.5 T8":            (8.0, [("A", [4.25, 5.0], [0, 0]), ("C", [5.75, 5.0], [0, 0])]),
 "D2 A-C tangential sep1.5 T8":      (8.0, [("A", [4.25, 5.0], [0, 0.6]), ("C", [5.75, 5.0], [0, -0.6])]),
 "D3 A-C rest sep1.5 + B far T8":    (8.0, [("A", [4.25, 5.0], [0, 0]), ("C", [5.75, 5.0], [0, 0]), ("B", [8.0, 8.0], [-0.2, 0.0])]),
 "D4 A-C tang + B moving T8":        (8.0, [("A", [4.25, 5.0], [0, 0.6]), ("C", [5.75, 5.0], [0, -0.6]), ("B", [8.0, 2.0], [-0.3, 0.3])]),
 "D5 A-C rest + C-B far + B moving": (8.0, [("A", [4.25, 5.0], [0, 0]), ("C", [5.75, 5.0], [0, 0]), ("B", [8.5, 8.5], [-0.3, -0.3]), ("C", [1.5, 8.5], [0.2, -0.2])]),
 "D6 A-C rest sep1.5 T20":           (20.0, [("A", [4.25, 5.0], [0, 0]), ("C", [5.75, 5.0], [0, 0])]),
 "D7 A-C tang sep1.5 T20":           (20.0, [("A", [4.25, 5.0], [0, 0.6]), ("C", [5.75, 5.0], [0, -0.6])]),
}

def run(T, parts, dt=0.004):
    setup = dict(particles=[{"species": s, "pos": p, "vel": v} for s, p, v in parts], duration=T, sample_dt=dt)
    out = cm.predict(setup)
    n = len(parts); sp = [s for s, _, _ in parts]
    minsep = {}
    wall = 1e9; ac_sub1 = 0; in_sub1 = False; ac_min = 1e9
    for smp in out:
        P = [q["pos"] for q in smp["particles"]]
        for i in range(n):
            x, y = P[i]; wall = min(wall, x, y, 10 - x, 10 - y)
            for j in range(i + 1, n):
                r = math.dist(P[i], P[j]); key = sp[i] + sp[j] + f"{i}{j}"
                minsep[key] = min(minsep.get(key, 1e9), r)
                if (i, j) == (0, 1):
                    ac_min = min(ac_min, r)
                    if r < 1.0 and not in_sub1: ac_sub1 += 1; in_sub1 = True
                    if r >= 1.0: in_sub1 = False
    return ac_min, ac_sub1, wall, minsep

for name, (T, parts) in CANDS.items():
    ac_min, ac_sub1, wall, ms = run(T, parts)
    others = {k: round(v, 2) for k, v in ms.items() if k[2:] != "01"}
    print(f"{name:34s} A-C min {ac_min:.3f} sub1-approaches {ac_sub1}  wall-clear {wall:.2f}  other-pair mins {others}")
