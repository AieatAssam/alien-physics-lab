"""Pre-registered scorer for round-2 runs 2026-11-30/r2/lab-c/001-004 (lab-c, Nullius).

Rules are those written in NOTEBOOK round 2 of 2026-11-30 before these results were read:
  Q1 (held if true): max pairwise spread of pair separation <= 0.5 over t <= 2.5 across the four runs.
     Falsifier: any run pair differs by more than 1.0 in separation at some t >= 1.5.
  Q2 (check, not a verdict): minimum separation over the run should be below 5.0.
  Q3 (report only): mean separation at t = 2.5, no prediction.

Separation = |x_particle1 - x_particle0| at each common sample time. Spread = max over common times of
(max - min) across the runs. Same definition as score_2026-11-30_r1.py.

Usage: python3 -I score_2026-11-30_r2.py <repo_root>
"""
import json
import math
import os
import sys

root = sys.argv[1]
runs = [f"2026-11-30/r2/lab-c/{n:03d}" for n in range(1, 5)]


def load(rid):
    path = os.path.join(root, "results", *rid.split("/")) + ".json"
    with open(path) as f:
        res = json.load(f)
    assert res["status"] == "ok", (rid, res.get("status"))
    seps = {}
    for s in res["samples"]:
        p = s["particles"]
        seps[round(s["t"], 6)] = math.dist(p[0]["pos"], p[1]["pos"])
    return seps


data = {rid: load(rid) for rid in runs}
common = sorted(set.intersection(*(set(d) for d in data.values())))
print("common sample times:", len(common), "from t=%.4f to t=%.4f" % (common[0], common[-1]))

# Q1: max spread over t <= 2.5, and falsifier over t >= 1.5
spread_early = 0.0
spread_late = 0.0
pair_max_late = 0.0
for t in common:
    vals = [data[r][t] for r in runs]
    if t <= 2.5 + 1e-9:
        spread_early = max(spread_early, max(vals) - min(vals))
    if t >= 1.5 - 1e-9:
        spread_late = max(spread_late, max(vals) - min(vals))
        pair_max_late = max(pair_max_late, max(vals) - min(vals))

print("Q1 max spread t<=2.5: %.4f (held if <= 0.5)" % spread_early)
print("Q1 falsifier max spread t>=1.5: %.4f (triggers if > 1.0)" % spread_late)
print("Q1 verdict:", "HELD" if spread_early <= 0.5 and spread_late <= 1.0 else "NOT HELD")

# Q2: minimum separation per run
for r in runs:
    d = data[r]
    tmin = min(d, key=d.get)
    print("Q2 %s min sep %.4f at t=%.4f  (below 5.0: %s)" % (r, d[tmin], tmin, d[tmin] < 5.0))

# Q3: separation at t = 2.5 per run (report only)
t_ref = min(common, key=lambda t: abs(t - 2.5))
vals = [data[r][t_ref] for r in runs]
print("Q3 sep at t=%.4f per run:" % t_ref, ["%.4f" % v for v in vals], "mean %.4f" % (sum(vals) / len(vals)))
