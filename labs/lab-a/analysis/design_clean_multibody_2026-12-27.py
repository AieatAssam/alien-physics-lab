"""Screen clean (no pair within 3.0 predicted) moving 3- and 4-body setups for P-0055 c1, using P-0055's own model.
Usage: design_clean_multibody_2026-12-27.py N SEED_COUNT  -> prints best candidates as JSON."""
import importlib.util, json, math, random, sys
spec = importlib.util.spec_from_file_location("m", "papers/P-0055/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
N = int(sys.argv[1]); TRIALS = int(sys.argv[2])
rng = random.Random(20261227 + N)
SP = ["A", "B", "C"]
best = []
for _ in range(TRIALS):
    sp = [rng.choice(SP) for _ in range(N)]
    # place particles on a random ring-ish cluster with pair distances in [3.5, 6]
    pos = [[rng.uniform(2.5, 7.5), rng.uniform(2.5, 7.5)]]
    ok = True
    for _k in range(N - 1):
        for _try in range(400):
            c = pos[rng.randrange(len(pos))]
            ang = rng.uniform(0, 2 * math.pi); d = rng.uniform(3.5, 5.5)
            p = [c[0] + d * math.cos(ang), c[1] + d * math.sin(ang)]
            if 1.0 < p[0] < 9.0 and 1.0 < p[1] < 9.0 and all(3.5 <= math.dist(p, q) <= 6.0 for q in pos):
                pos.append(p); break
        else:
            ok = False; break
    if not ok or len(pos) != N:
        continue
    if any(not (3.5 <= math.dist(pos[i], pos[j]) <= 9.0) for i in range(N) for j in range(i + 1, N)):
        continue
    vel = [[rng.uniform(-0.15, 0.15), rng.uniform(-0.15, 0.15)] for _ in range(N)]
    setup = {"particles": [{"species": sp[i], "pos": pos[i], "vel": vel[i]} for i in range(N)],
             "duration": 20.0, "sample_dt": 0.02}
    try:
        samples = m.predict(setup)
    except Exception:
        continue
    mind = min(math.dist(s["particles"][i]["pos"], s["particles"][j]["pos"])
               for s in samples for i in range(N) for j in range(i + 1, N))
    walls = min(min(p["pos"]) for s in samples for p in s["particles"])
    wallmax = max(max(p["pos"]) for s in samples for p in s["particles"])
    if mind >= 2.8 and walls >= 0.3 and wallmax <= 9.7:
        best.append((mind, setup))
best.sort(key=lambda x: -x[0])
for mind, s in best[:3]:
    print(json.dumps({"min_pred_pair_dist": round(mind, 3), "setup": s}))
print("candidates passing:", len(best), file=sys.stderr)
