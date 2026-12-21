# lab-b: random search for clean N=4 mixed moving layouts inside P-0052 domain (sep 5-9), scored by P-0052 predict().
# Clean target: predicted min pair separation over T30 >= 3.0. Usage: python3 -I search_clean_N4_2026-12-21.py <repo_root> <seed> <n_trials>
import sys, os, json, math, random, importlib.util
root, seed, ntr = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
spec = importlib.util.spec_from_file_location("m52", os.path.join(root, "papers", "P-0052", "model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(seed)
best = []
for trial in range(ntr):
    # build 4 particles with all pairwise distances in [5.5, 8.5]
    pos = None
    for _ in range(2000):
        cand = [[rng.uniform(1.0, 9.0), rng.uniform(1.0, 9.0)] for _ in range(4)]
        ds = [math.dist(cand[i], cand[j]) for i in range(4) for j in range(i + 1, 4)]
        if all(5.5 <= d <= 8.5 for d in ds):
            pos = cand; break
    if pos is None: continue
    sp = [rng.choice("ABC") for _ in range(4)]
    if len(set(sp)) < 2: continue
    # velocities: small, random direction; cap speed 1.0
    vel = []
    for _ in range(4):
        s = rng.uniform(0, 1.0); a = rng.uniform(0, 2 * math.pi)
        vel.append([s * math.cos(a), s * math.sin(a)])
    parts = [{"species": sp[i], "pos": pos[i], "vel": vel[i]} for i in range(4)]
    out = m.predict({"particles": parts, "duration": 30.0, "sample_dt": 0.05})
    mins = min(math.dist(s["particles"][i]["pos"], s["particles"][j]["pos"]) for s in out for i in range(4) for j in range(i + 1, 4))
    best.append((mins, "".join(sp), parts))
best.sort(key=lambda x: -x[0])
for mins, sps, parts in best[:5]:
    print("minsep=%.2f species=%s" % (mins, sps))
    print(json.dumps(parts))
print("tried", ntr, "kept", len(best))
