# Random search for contact-free 8-particle layouts (A,B,C mixed, speed 0.3, T30) under the P-0036 pair-summed law.
# Keeps layouts whose predicted min pair separation over T30 is >= 1.5 (contact-free). Usage: <repo_root> <scorer_path> <seed>
import sys, math, importlib.util, itertools, json, random
import numpy as np
root, scorer, seed = sys.argv[1], sys.argv[2], int(sys.argv[3])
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
found = []
for trial in range(40):
    # 4x2 jittered lattice in the box, spacing ~2.5 in x and ~3.3 in y
    cells = [(gx, gy) for gx in range(4) for gy in range(2)]
    rng.shuffle(cells)
    pos = []
    for gx, gy in cells:
        x = 1.25 + gx * 2.5 + rng.uniform(-0.6, 0.6)
        y = 2.5 + gy * 5.0 + rng.uniform(-0.8, 0.8)
        pos.append((x, y))
    sp = SP[:]
    rng.shuffle(sp)
    ang = [rng.uniform(0, 2 * math.pi) for _ in pos]
    vel = [(0.3 * math.cos(a), 0.3 * math.sin(a)) for a in ang]
    parts = [{"species": s, "pos": [round(p[0], 3), round(p[1], 3)], "vel": [round(v[0], 3), round(v[1], 3)]}
             for p, s, v in zip(pos, sp, vel)]
    init_min = min(math.dist(pos[i], pos[j]) for i, j in itertools.combinations(range(8), 2))
    if init_min < 1.5:
        continue
    pred = sc.predict_path({"particles": parts, "duration": T, "sample_dt": DT}, times)
    m = min((math.dist(pred[k, i], pred[k, j]), k, i, j) for k in range(len(times))
            for i, j in itertools.combinations(range(8), 2))
    print(f"trial {trial}: init_min={init_min:.2f} T30 pred_min={m[0]:.3f} at t={times[m[1]]:.2f} pair {sp[m[2]]}{m[2]}-{sp[m[3]]}{m[3]}", flush=True)
    if m[0] >= 1.5:
        found.append({"pred_min": m[0], "particles": parts})
        print("FOUND " + json.dumps(parts), flush=True)
print("total found", len(found))
json.dump(found, open(f"/tmp/grant_found_{seed}.json", "w"))
