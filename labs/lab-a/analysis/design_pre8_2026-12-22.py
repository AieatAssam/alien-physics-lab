"""Lab-a research design, 2026-12-22: 8 mixed moving particles (A,B,C,A,B,C,A,B), speed 0.1-0.3, T 3.5, sample_dt 0.01.
Screen: all initial pair distances >= 3.0 (packing is feasible in 10 x 10 for 8 points), and the pair-sum law's minimum
pair separation over the run >= 3.0. Among passing candidates pick the largest law minimum separation. Seeded.
Run: python3 -I design_pre8_2026-12-22.py"""
import importlib.util, json, math, os, random
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("ta", os.path.join(ROOT, "labs/lab-a/analysis/triple_additivity_2026-12-13.py"))
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
rng = random.Random(20261222 + 8)
SPECIES = ["A", "B", "C", "A", "B", "C", "A", "B"]
N = len(SPECIES)
cands = []
tries = 0
while len(cands) < 40 and tries < 20000:
    tries += 1
    pts = []
    for _k in range(N):
        for _ in range(300):
            q = [rng.uniform(0.5, 9.5), rng.uniform(0.5, 9.5)]
            if all(math.dist(q, p0) >= 3.0 for p0 in pts):
                pts.append(q)
                break
        else:
            break
    if len(pts) == N:
        cands.append(pts)
print("placements tried", tries, "accepted", len(cands))
best = None
for pts in cands:
    parts = []
    for s, p in zip(SPECIES, pts):
        sp = rng.uniform(0.1, 0.3); th = rng.uniform(0, 2 * math.pi)
        parts.append({"species": s, "pos": [round(p[0], 3), round(p[1], 3)],
                      "vel": [round(sp * math.cos(th), 3), round(sp * math.sin(th), 3)]})
    setup = {"particles": parts, "duration": 3.5, "sample_dt": 0.01}
    out = ta.run({"setup": setup})
    m = min(math.dist(pos[i], pos[j]) for pos in out.values() for i in range(N) for j in range(i + 1, N))
    if m >= 3.0 and (best is None or m > best[0]):
        best = (m, setup)
if best:
    print("best law min pair separation over T3.5:", round(best[0], 3))
    print(json.dumps(best[1]))
    json.dump(best[1], open(os.path.join(HERE, "design_pre8_2026-12-22.json"), "w"), indent=1)
else:
    print("no passing candidate")
