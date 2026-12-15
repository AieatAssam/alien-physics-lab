"""Score 2026-12-15/r1/lab-vernier/001-004 against the frozen prereg predictions (bar RMSE/L 0.02).
Usage: python3 -I score_round1_2026-12-15.py <repo_root>
Compares stored predictions at their times with the nearest measured sample (tracker, pooled over particles and coords).
"""
import json, math, sys, os

root = sys.argv[1]
prereg = json.load(open(os.path.join(root, "labs/lab-vernier/analysis/prereg_round1_2026-12-15.json")))
L = 10.0
for rid_n in ["001", "002", "003", "004"]:
    rid = f"2026-12-15/r1/lab-vernier/{rid_n}"
    res = json.load(open(os.path.join(root, f"results/{rid[:10]}/r1/lab-vernier/{rid_n}.json")))
    pre = prereg[rid]["predicted_positions_every_0.5"]
    samples = res["samples"]
    rows = []
    for tp, *pos_pred in [(p[0], *p[1:]) for p in pre]:
        s = min(samples, key=lambda s: abs(s["t"] - tp))
        pts = s["particles"]
        se = 0.0; n = 0; ok = True
        for k, pp in enumerate(pos_pred):
            mp = pts[k]["pos"]
            if not all(math.isfinite(x) for x in pp):
                ok = False
            se += (mp[0] - pp[0]) ** 2 + (mp[1] - pp[1]) ** 2
            n += 2
        rmse = math.sqrt(se / n) / L if ok else float("nan")
        rows.append((tp, abs(s["t"] - tp), rmse))
    # pooled RMSE over all prediction times with t <= T
    vals = [r[2] for r in rows if math.isfinite(r[2])]
    pooled = math.sqrt(sum(v * v for v in vals) / len(vals))
    print(f"{rid}: pooled-by-time RMSE/L (bar 0.02) = {pooled:.4f}")
    for tp, dt, v in rows:
        print(f"   t={tp:4.1f}  |dt|={dt:.4f}  RMSE/L={v:.4f}")
