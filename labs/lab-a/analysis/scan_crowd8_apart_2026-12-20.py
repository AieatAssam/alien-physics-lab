"""Scan 8-particle mixed-species moving layouts for a crowd that stays apart under the pair-sum law
(K table + p1.5 tail, T 10). Goal: a non-contact crowd, so the pair-sum test is not dominated by encounters.
Score = min pair separation over the run (higher is better). Seeded, deterministic.
Run: python3 -I scan_crowd8_apart_2026-12-20.py"""
import importlib.util, math, random
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", f"{ROOT}/labs/lab-a/analysis/triple_additivity_2026-12-13.py")
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
K_BASE = ta.K
def K15(r):
    if r <= 9.0: return K_BASE(r)
    return 11.624 * (9.0 / r) ** 1.5
ta.K = K15
SPEC = ["A", "B", "C", "A", "B", "C", "A", "B"]
def min_sep(req):
    law = ta.run(req); m = 1e9
    for pos in law.values():
        for i in range(8):
            for j in range(i + 1, 8):
                m = min(m, math.dist(pos[i], pos[j]))
    return m
rng = random.Random(20261220)
best = []
for trial in range(24):
    pts = []
    while len(pts) < 8:
        p = [rng.uniform(1.0, 9.0), rng.uniform(1.0, 9.0)]
        if all(math.dist(p, q) >= 2.5 for q in pts): pts.append(p)
    vel = [[rng.uniform(-0.15, 0.15), rng.uniform(-0.15, 0.15)] for _ in range(8)]
    req = {"setup": {"particles": [{"species": SPEC[i], "pos": [round(pts[i][0], 3), round(pts[i][1], 3)],
                                    "vel": [round(vel[i][0], 3), round(vel[i][1], 3)]} for i in range(8)],
                     "duration": 10.0, "sample_dt": 0.05}}
    ms = min_sep(req)
    best.append((ms, trial, req))
best.sort(key=lambda x: -x[0])
for ms, trial, req in best[:5]:
    print(f"trial {trial}: min pair sep over T10 = {ms:.3f}")
print(best[0][2]["setup"]["particles"])
import json
json.dump(best[0][2], open(__file__.replace(".py", "_best.json"), "w"), indent=1)
