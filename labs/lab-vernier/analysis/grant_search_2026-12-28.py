"""Seeded random screen for a 3-body mixed interior layout, tonight's grant (lab-vernier, 2026-12-28).
MODEL-BASED SELECTION: candidates are ranked by the frozen A/B/C model (charge_mass_model_2026-12-14.py). Disclosed in notebook.
Criteria: first pair under 1.0 occurs at t in [0.5, T-1]; min pair sep over the run >= 0.6 (no contact);
min wall clearance over the run >= 1.0 (interior), T=6, start box [3.5,6.5]^2. Run: python3 -I grant_search_2026-12-28.py <repo_root>
"""
import importlib.util, math, os, random, sys

REPO = sys.argv[1]
spec = importlib.util.spec_from_file_location(
    "cm", os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cm)
L = 10.0
T = 6.0
rng = random.Random(20261228)
SPECIES = ["A", "B", "C"]
out = []


def msep(ps):
    return min(math.dist(ps[i], ps[j]) for i in range(len(ps)) for j in range(i + 1, len(ps)))


tried = 0
while tried < 240:
    tried += 1
    sp = ["A", "B", "C"]
    pos = [[rng.uniform(3.5, 6.5), rng.uniform(3.5, 6.5)] for _ in range(3)]
    if min(math.dist(pos[i], pos[j]) for i in range(3) for j in range(i + 1, 3)) > 3.0:
        continue
    vel = [[rng.uniform(-0.4, 0.4), rng.uniform(-0.4, 0.4)] for _ in range(3)]
    setup = dict(particles=[{"species": sp[i], "pos": pos[i], "vel": vel[i]} for i in range(3)],
                 duration=T, sample_dt=0.02)
    pred = cm.predict(setup)
    dmin, wmin, t1 = 9e9, 9e9, None
    for s in pred:
        ps = [p["pos"] for p in s["particles"]]
        d = msep(ps)
        dmin = min(dmin, d)
        wmin = min(wmin, min(min(min(p), L - max(p)) for p in ps))
        if t1 is None and d < 1.0:
            t1 = s["t"]
    if t1 is None or not (0.5 <= t1 <= T - 1) or dmin < 0.6 or wmin < 1.0:
        continue
    out.append((dmin, t1, wmin, setup))

print(f"tried={tried} passing={len(out)}")
out.sort(key=lambda r: -r[0])
for dmin, t1, wmin, setup in out[:8]:
    print(f"min_sep={dmin:.3f} t_first_sub1={t1:.2f} min_wall={wmin:.2f}  " +
          "  ".join(f"{p['species']}{[round(x,3) for x in p['pos']]}v{[round(x,3) for x in p['vel']]}"
                    for p in setup["particles"]))
