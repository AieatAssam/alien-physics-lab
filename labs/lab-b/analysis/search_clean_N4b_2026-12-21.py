# lab-b: two-stage search for clean N=4 mixed moving layouts in P-0052 domain (all pairwise sep in [5.5, 8.5]).
# Stage 1: sample many layouts, keep those with all pair distances in range (cheap). Stage 2: several species/velocity draws
# per layout, scored by P-0052 predict(): predicted min pair separation over T30 (want >= 3.0).
# Usage: python3 -I search_clean_N4b_2026-12-21.py <repo_root> <seed> <n_layouts> <n_draws>
import sys, os, json, math, random, importlib.util
root, seed, nl, nd = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
spec = importlib.util.spec_from_file_location("m52", os.path.join(root, "papers", "P-0052", "model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(seed)
feas = []
for _ in range(nl):
    c = [[rng.uniform(0.5, 9.5), rng.uniform(0.5, 9.5)] for _ in range(4)]
    ds = [math.dist(c[i], c[j]) for i in range(4) for j in range(i + 1, 4)]
    if all(5.5 <= d <= 8.5 for d in ds):
        feas.append(c)
print("feasible layouts", len(feas))
best = []
for c in feas[:400]:
    for _ in range(nd):
        sp = [rng.choice("ABC") for _ in range(4)]
        if len(set(sp)) < 2: continue
        v = [[rng.uniform(-0.6, 0.6), rng.uniform(-0.6, 0.6)] for _ in range(4)]
        parts = [{"species": sp[i], "pos": c[i], "vel": v[i]} for i in range(4)]
        out = m.predict({"particles": parts, "duration": 30.0, "sample_dt": 0.1})
        mins = min(math.dist(s["particles"][i]["pos"], s["particles"][j]["pos"]) for s in out for i in range(4) for j in range(i+1, 4))
        best.append((mins, "".join(sp), parts))
best.sort(key=lambda x: -x[0])
for mins, sps, parts in best[:4]:
    print("minsep=%.2f species=%s" % (mins, sps)); print(json.dumps(parts))
print("evaluated", len(best))
