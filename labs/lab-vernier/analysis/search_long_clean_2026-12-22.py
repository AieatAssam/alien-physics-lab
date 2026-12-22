"""Fixed-seed search (lab-vernier, 2026-12-22) for mixed moving designs that the frozen model keeps apart for T 30:
initial min spacing >= 3.5, model min pair separation >= 2.5, model wall clearance >= 0.5 (no wall effect in the window).
Selection uses the frozen model's own prediction, so it is disclosed. Run: python3 -I search_long_clean_2026-12-22.py <repo> <n_bodies> <n_candidates>
"""
import importlib.util, json, math, os, random, sys
REPO, n, ncand = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
spec = importlib.util.spec_from_file_location("cm", os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)
rng = random.Random(2212 + n)
def min_sep(ps):
    return min(math.dist(ps[i], ps[j]) for i in range(len(ps)) for j in range(i + 1, len(ps)))
T = 30.0; sdt = round(T / 2000, 9)
species_cycle = ["A", "B", "C", "A", "B", "C", "A", "B"]
found = []
for c in range(ncand):
    for _ in range(5000):
        pos = [[rng.uniform(2.5, 7.5), rng.uniform(2.5, 7.5)] for _ in range(n)]
        if min_sep(pos) >= 3.5:
            break
    else:
        continue
    parts = [{"species": species_cycle[i], "pos": pos[i], "vel": [rng.uniform(-0.06, 0.06), rng.uniform(-0.06, 0.06)]} for i in range(n)]
    setup = {"particles": parts, "duration": T, "sample_dt": sdt}
    pred = cm.predict(setup)
    msep = min(min_sep([p["pos"] for p in s["particles"]]) for s in pred)
    wall = min(min(min(p["pos"][0], 10 - p["pos"][0], p["pos"][1], 10 - p["pos"][1]) for p in s["particles"]) for s in pred)
    if msep >= 2.5 and wall >= 0.5:
        found.append({"particles": parts, "model_min_sep": round(msep, 3), "model_wall_clear": round(wall, 3)})
print(json.dumps(found))
