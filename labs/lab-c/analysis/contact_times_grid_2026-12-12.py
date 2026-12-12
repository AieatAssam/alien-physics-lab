# First-contact times (any pair < 2.0, and < 1.0) for candidate 8-particle grid layouts under the P-0036 pair-summed law.
# Usage: <repo_root> <scorer_path>
import sys, math, importlib.util, itertools, json
root, scorer = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("sc", scorer)
sc = importlib.util.module_from_spec(spec)
sys.argv = [scorer, root]
spec.loader.exec_module(sc)
sc.H = 0.002
DT = 0.02
T = 12.0
times = [round(i * DT, 9) for i in range(int(round(T / DT)) + 1)]
def mk(pos, sp, vel):
    return [{"species": s, "pos": [round(p[0], 3), round(p[1], 3)], "vel": [round(v[0], 3), round(v[1], 3)]} for p, s, v in zip(pos, sp, vel)]
grid3 = [(x, y) for x in (2.0, 5.0, 8.0) for y in (2.0, 5.0, 8.0) if (x, y) != (5.0, 5.0)]
grid25 = [(x, y) for x in (2.5, 5.0, 7.5) for y in (2.5, 5.0, 7.5) if (x, y) != (5.0, 5.0)]
sp = ["A", "B", "C", "A", "B", "C", "A", "B"]
zero = [(0.0, 0.0)] * 8
cases = {
    "grid3_zero": mk(grid3, sp, zero),
    "grid3_tangential": mk(grid3, sp, [(0.3 * -(y - 5) / math.dist((x, y), (5, 5)), 0.3 * (x - 5) / math.dist((x, y), (5, 5))) for x, y in grid3]),
    "grid25_zero": mk(grid25, sp, zero),
    "grid25_tangential": mk(grid25, sp, [(0.3 * -(y - 5) / math.dist((x, y), (5, 5)), 0.3 * (x - 5) / math.dist((x, y), (5, 5))) for x, y in grid25]),
}
for name, parts in cases.items():
    pred = sc.predict_path({"particles": parts, "duration": T, "sample_dt": DT}, times)
    tc1 = next((times[k] for k in range(len(times)) if any(math.dist(pred[k, i], pred[k, j]) < 2.0 for i, j in itertools.combinations(range(8), 2))), None)
    tc2 = next((times[k] for k in range(len(times)) if any(math.dist(pred[k, i], pred[k, j]) < 1.0 for i, j in itertools.combinations(range(8), 2))), None)
    init = min(math.dist(parts[i]["pos"], parts[j]["pos"]) for i, j in itertools.combinations(range(8), 2))
    print(f"{name}: init_min={init:.2f} first<2.0 at t={tc1}  first<1.0 at t={tc2}")
