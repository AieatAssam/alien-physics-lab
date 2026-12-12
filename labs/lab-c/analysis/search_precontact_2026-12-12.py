# Search 8-particle mixed layouts (speed 0.3, T30) for the longest pre-contact window under the P-0036 pair-summed law.
# Contact time t_c = first time any pair separation drops below 2.0. Keeps layouts with t_c >= 10.
# Usage: <repo_root> <scorer_path> <seed> <trials>
import sys, math, importlib.util, itertools, json, random
root, scorer, seed, trials = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
spec = importlib.util.spec_from_file_location("sc", scorer)
sc = importlib.util.module_from_spec(spec)
sys.argv = [scorer, root]
spec.loader.exec_module(sc)
sc.H = 0.004
DT = 0.05
T = 30.0
times = [round(i * DT, 9) for i in range(int(round(T / DT)) + 1)]
rng = random.Random(seed)
SP = ["A", "B", "C", "A", "B", "C", "A", "B"]
best = []
for trial in range(trials):
    cells = [(gx, gy) for gx in range(4) for gy in range(2)]
    rng.shuffle(cells)
    pos = [(1.25 + gx * 2.5 + rng.uniform(-0.6, 0.6), 2.5 + gy * 5.0 + rng.uniform(-0.8, 0.8)) for gx, gy in cells]
    sp = SP[:]
    rng.shuffle(sp)
    vel = [(0.3 * math.cos(a), 0.3 * math.sin(a)) for a in [rng.uniform(0, 2 * math.pi) for _ in pos]]
    parts = [{"species": s, "pos": [round(p[0], 3), round(p[1], 3)], "vel": [round(v[0], 3), round(v[1], 3)]}
             for p, s, v in zip(pos, sp, vel)]
    pred = sc.predict_path({"particles": parts, "duration": T, "sample_dt": DT}, times)
    tc = None
    for k in range(len(times)):
        if any(math.dist(pred[k, i], pred[k, j]) < 2.0 for i, j in itertools.combinations(range(8), 2)):
            tc = times[k]
            break
    tc = T if tc is None else tc
    print(f"trial {trial}: t_c={tc:.2f}", flush=True)
    if tc >= 10.0:
        best.append((tc, parts))
        print("KEEP " + json.dumps(parts), flush=True)
best.sort(key=lambda z: -z[0])
json.dump(best, open(f"precontact_seed{seed}.json", "w"))
print("kept", len(best))
