# lab-b: constructive search over rotated squares (side 5.5 to 6.0, all six pair distances in [5, 9]) with mixed species,
# small moving velocities. Scored by P-0052 predict(): predicted min pair separation over T30 (want >= 3.0 for a clean run).
# Usage: python3 -I search_square_2026-12-21.py <repo_root> <seed> <n_trials>
import sys, os, json, math, random, importlib.util
root, seed, ntr = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
spec = importlib.util.spec_from_file_location("m52", os.path.join(root, "papers", "P-0052", "model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(seed)
pats = ["ACAC", "ABCB", "ABAC", "ACBC", "AACC", "ABCA", "BCBC", "ABBC"]
res = []
for _ in range(ntr):
    s = rng.uniform(5.5, 6.0); th = rng.uniform(0, math.pi / 2)
    h = s / math.sqrt(2)
    base = [(-s/2, -s/2), (s/2, -s/2), (s/2, s/2), (-s/2, s/2)]  # square of side s
    cx, cy = rng.uniform(3.5, 6.5), rng.uniform(3.5, 6.5)
    pos = [[cx + math.cos(th)*bx - math.sin(th)*by, cy + math.sin(th)*bx + math.cos(th)*by] for bx, by in base]
    if not all(-0.0 <= p[0] <= 10 and 0.0 <= p[1] <= 10 for p in pos): continue
    ds = [math.dist(pos[i], pos[j]) for i in range(4) for j in range(i+1, 4)]
    if not all(5.0 <= d <= 9.0 for d in ds): continue
    pat = rng.choice(pats)
    spin = rng.choice([-1, 1]) * rng.uniform(0.0, 0.4)
    vel = []
    for p in pos:  # tangential spin plus small drift
        vel.append([-spin * (p[1] - cy), spin * (p[0] - cx)])
    parts = [{"species": pat[i], "pos": pos[i], "vel": vel[i]} for i in range(4)]
    out = m.predict({"particles": parts, "duration": 30.0, "sample_dt": 0.1})
    mins = min(math.dist(sp["particles"][i]["pos"], sp["particles"][j]["pos"]) for sp in out for i in range(4) for j in range(i+1, 4))
    res.append((mins, pat, round(s,2), round(spin,3), parts))
res.sort(key=lambda x: -x[0])
print("kept", len(res))
for mins, pat, s, spin, parts in res[:5]:
    print("minsep=%.2f pattern=%s side=%.2f spin=%.3f" % (mins, pat, s, spin))
    print(json.dumps(parts))
