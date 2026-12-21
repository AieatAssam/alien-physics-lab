"""Design in-domain review runs for P-0052 (lab-keystone), filed 2026-12-21 round 2.

Domain of P-0052: species A/B/C, 1 to 4 particles, every initial pairwise separation in [5, 9].
Design: 4 moving mixed particles, T 30 (long, moving), chosen so the paper's own model predicts a clean run
(minimum predicted separation >= 3.0 over the whole run). Positions and velocities are rounded to 3 decimals and
the domain check is re-applied after rounding. The paper's model.py is read from the repo checkout and imported
by path; nothing is written outside out/.

Usage: python3 design_review_P0052_2026-12-21.py <repo_root> <out_json>
"""
import importlib.util
import json
import math
import random
import sys

repo, out_json = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("p52", f"{repo}/papers/P-0052/model.py")
p52 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p52)

DUR, DT = 30.0, 0.015
SPECIES_SETS = [
    ["A", "B", "C", "B"],
    ["A", "C", "A", "B"],
    ["B", "C", "C", "A"],
    ["C", "A", "B", "C"],
    ["A", "B", "C", "A"],
    ["B", "B", "C", "A"],
    ["A", "C", "C", "B"],
]
rng = random.Random(20261222)


def pair_ok(pos):
    for i in range(len(pos)):
        for j in range(i + 1, len(pos)):
            d = math.dist(pos[i], pos[j])
            if not (5.2 <= d <= 8.8):
                return False
    return True


def draw(species):
    for _ in range(100000):
        pos = [[round(rng.uniform(1.0, 9.0), 3), round(rng.uniform(1.0, 9.0), 3)] for _ in species]
        if not pair_ok(pos):
            continue
        vel = [[round(rng.uniform(-0.6, 0.6), 3), round(rng.uniform(-0.6, 0.6), 3)] for _ in species]
        parts = [{"species": s, "pos": p, "vel": v} for s, p, v in zip(species, pos, vel)]
        return {"particles": parts, "duration": DUR, "sample_dt": round(DUR / 2000, 9)}
    raise RuntimeError("no configuration drawn")


def min_sep(samples):
    m = float("inf")
    for s in samples:
        ps = s["particles"]
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                m = min(m, math.dist(ps[i]["pos"], ps[j]["pos"]))
    return m


accepted = []
for species in SPECIES_SETS:
    if len(accepted) == 4:
        break
    for attempt in range(120):
        setup = draw(species)
        samples = p52.predict(setup)
        ms = min_sep(samples)
        if ms >= 3.0:
            accepted.append({"setup": setup, "predicted_min_sep": round(ms, 3)})
            print(json.dumps({"species": species, "pred_min_sep": round(ms, 3)}), flush=True)
            break
    else:
        print(json.dumps({"species": species, "result": "no clean candidate in 60 draws"}), flush=True)

with open(out_json, "w") as f:
    json.dump(accepted, f, indent=1)
print("wrote", len(accepted), "candidates to", out_json)
