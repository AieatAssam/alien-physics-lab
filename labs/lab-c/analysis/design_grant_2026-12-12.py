# Design and pre-check 8-particle grant layouts with the P-0036 pair-summed law (T30, speed 0.3).
# Usage: python3 design_grant_2026-12-12.py <repo_root> <scorer_path>   (needs numpy)
import sys, math, importlib.util, itertools, json
import numpy as np
root, scorer = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("sc", scorer)
sc = importlib.util.module_from_spec(spec)
sys.argv = [scorer, root]
spec.loader.exec_module(sc)
sc.H = 0.004
T, DT = 30.0, 0.02
times = [round(i * DT, 9) for i in range(int(round(T / DT)) + 1)]

def path_min(parts, T=T):
    ts = [t for t in times if t <= T + 1e-9]
    pred = sc.predict_path({"particles": parts, "duration": T, "sample_dt": DT}, ts)
    n = len(parts)
    mins = [(min(math.dist(pred[k, i], pred[k, j]) for k in range(len(ts))), i, j)
            for i, j in itertools.combinations(range(n), 2)]
    return min(mins)

def mk(pos, sp, vel):
    return [{"species": s, "pos": [round(p[0], 3), round(p[1], 3)], "vel": [round(v[0], 3), round(v[1], 3)]}
            for p, s, v in zip(pos, sp, vel)]

grid = [(x, y) for x in (2.0, 5.0, 8.0) for y in (2.0, 5.0, 8.0) if (x, y) != (5.0, 5.0)]
sp = ["A", "B", "C", "A", "B", "C", "A", "B"]
cands = {}
# (a) proposal layout, tangential velocity 0.3 about the centre
tang = [(0.3 * -(y - 5) / math.dist((x, y), (5, 5)), 0.3 * (x - 5) / math.dist((x, y), (5, 5))) for x, y in grid]
cands["grid_tangential"] = mk(grid, sp, tang)
# (b) same layout, zero velocity (velocity control)
cands["grid_zero_vel"] = mk(grid, sp, [(0.0, 0.0)] * 8)
# (c) same layout, radial inward velocity 0.3
rad = [(-0.3 * (x - 5) / math.dist((x, y), (5, 5)), -0.3 * (y - 5) / math.dist((x, y), (5, 5))) for x, y in grid]
cands["grid_inward"] = mk(grid, sp, rad)
for name, parts in cands.items():
    m, i, j = path_min(parts)
    print(f"{name}: predicted min pair sep over T30 = {m:.3f} (pair {sp[i]}{i}-{sp[j]}{j})", flush=True)
    print(json.dumps(parts), flush=True)
