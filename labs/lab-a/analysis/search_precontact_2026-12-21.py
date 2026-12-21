"""Seeded random search (lab-a, round 3) for pre-contact designs under the pair-sum law:
3 or 4 mixed-species moving particles, all initial pair separations in [5, 9], law min pair
separation > 2.6 for t <= 3.5 (margin over the 2.5 encounter marker). Prints the best candidates.
Run: python3 -I search_precontact_2026-12-21.py"""
import importlib.util, math, random, itertools
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", f"{ROOT}/labs/lab-a/analysis/triple_additivity_2026-12-13.py")
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)

def cand_ok(parts):
    n = len(parts)
    seps = [math.dist(parts[i]["pos"], parts[j]["pos"]) for i, j in itertools.combinations(range(n), 2)]
    return all(5.0 <= s <= 9.0 for s in seps)

def minsep(parts, T=3.5, dt=0.05):
    law = ta.run({"setup": {"particles": parts, "duration": T, "sample_dt": dt}})
    n = len(parts)
    return min(math.dist(law[t][i], law[t][j]) for t in law for i, j in itertools.combinations(range(n), 2))

rng = random.Random(20261221)
found = {3: [], 4: []}
tries = 0
while tries < 6000 and (len(found[3]) < 3 or len(found[4]) < 3):
    tries += 1
    n = rng.choice([3, 4])
    species = [rng.choice("ABC") for _ in range(n)]
    if len(set(species)) < 2:
        continue
    pos = [[round(rng.uniform(1.0, 9.0), 2), round(rng.uniform(1.0, 9.0), 2)] for _ in range(n)]
    vel = [[round(rng.uniform(-0.3, 0.3), 2), round(rng.uniform(-0.3, 0.3), 2)] for _ in range(n)]
    parts = [{"species": species[i], "pos": pos[i], "vel": vel[i]} for i in range(n)]
    if not cand_ok(parts):
        continue
    m = minsep(parts)
    if m > 2.6 and len(found[n]) < 3:
        found[n].append((round(m, 3), parts))
print("tries", tries)
for n in (3, 4):
    for m, parts in found[n]:
        print(n, "minsep", m, [(p["species"], p["pos"], p["vel"]) for p in parts])
