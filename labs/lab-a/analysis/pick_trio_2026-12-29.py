"""Pick a mixed moving trio (A, B, C) with all initial pairs in [3.5, 6], speeds <= 0.5, that H1 predicts keeps every pair >= 2.5 to T 10.
Deterministic (seeded). Freezes the H1 prediction for the chosen setup."""
import sys, math, json, random
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis")
import sim2
rng = random.Random(20261229)
SP = ["A", "B", "C"]
def trial():
    for _ in range(10000):
        pts = [[rng.uniform(1.0, 9.0), rng.uniform(1.0, 9.0)] for _ in range(3)]
        ds = [math.dist(pts[i], pts[j]) for i in range(3) for j in range(i + 1, 3)]
        if all(3.5 <= d <= 6.0 for d in ds):
            vs = [[rng.uniform(-0.5, 0.5), rng.uniform(-0.5, 0.5)] for _ in range(3)]
            yield [{"species": SP[i], "pos": [round(pts[i][0], 2), round(pts[i][1], 2)], "vel": [round(vs[i][0], 2), round(vs[i][1], 2)]} for i in range(3)]
best = None
for n, parts in enumerate(trial()):
    if n >= 25:
        break
    samples = [{"t": round(i * 0.02, 9)} for i in range(1, 501)]
    pred = sim2.predict({"particles": parts, "_samples": samples}, {"mode": "H1", "c_att": 1.0, "c_rep": 1.0}, H=0.002)
    mn = min(math.dist(pred[t][i], pred[t][j]) for t in pred for i in range(3) for j in range(i + 1, 3))
    print(n, round(mn, 3))
    if best is None or mn > best[0]:
        best = (mn, parts, pred)
mn, parts, pred = best
print("chosen min pair sep over T10 (H1):", round(mn, 3))
print(json.dumps(parts))
json.dump({"setup": {"particles": parts, "duration": 10.0, "sample_dt": 0.02}, "min_pair_sep_H1": mn,
           "pred": {f"{t:.2f}": pred[t] for t in sorted(pred)}},
          open("/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-a/analysis/preds_trio_2026-12-29.json", "w"))
