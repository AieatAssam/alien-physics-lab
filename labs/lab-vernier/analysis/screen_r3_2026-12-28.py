# Screen 4-body interior layouts with the frozen charge-mass model (lab-vernier, round 3, 2026-12-28).
# Model-based selection is disclosed in the notebook (rule 20). Usage: python3 -I <script> <repo_root>
import importlib.util, math, sys
spec = importlib.util.spec_from_file_location("cm", sys.argv[1] + "/labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py")
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)

def run(parts, T, dt):
    setup = dict(particles=[{"species": s, "pos": p, "vel": v} for s, p, v in parts], duration=T, sample_dt=dt)
    out = cm.predict(setup)
    minsep, minwall, sub1_t = 1e9, 1e9, None
    for smp in out:
        P = smp["particles"]
        for i in range(len(P)):
            x, y = P[i]["pos"]
            minwall = min(minwall, x, y, 10 - x, 10 - y)
            for j in range(i + 1, len(P)):
                r = math.dist(P[i]["pos"], P[j]["pos"])
                if r < minsep:
                    minsep = r
                if r < 1.0 and sub1_t is None:
                    sub1_t = smp["t"]
    return minsep, minwall, sub1_t

cands = {}
for s in [0.6, 0.8, 1.0, 1.2]:
    for d in [1.6, 2.0]:
        cx, cy = 5.0, 5.0
        parts = [("A", [cx - d/2, cy], [s, 0.0]), ("C", [cx + d/2, cy], [-s, 0.0]),
                 ("B", [cx, cy + 3.5], [0.0, -0.3]), ("A", [2.0, 2.0], [0.2, 0.2])]
        cands[f"AC s{s} d{d}"] = parts
for k, parts in cands.items():
    ms, mw, t1 = run(parts, 2.0, 0.001)
    print(f"{k:14s} minsep {ms:6.3f}  minwall {mw:6.3f}  first_sub1_t {t1}")
