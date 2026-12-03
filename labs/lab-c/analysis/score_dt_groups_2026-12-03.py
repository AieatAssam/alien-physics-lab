"""Pre-registered scorer for dt groups 2026-12-03/r1/lab-c/007-009 (dt 0.0025) and 010-012 (dt 0.0035).
Rule (labs/lab-c/NOTEBOOK.md, round-1 filings, written before results): window W = [3.5, 4.0];
Spread_W = max over common t in W of (max - min over runs of measured A-A separation); within a dt
group Spread_W <= 0.5 means reproducible at that dt. Read-only; run with python3 -I."""
import json, math, os
REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
GROUPS = {"dt0.0025": [7, 8, 9], "dt0.0035": [10, 11, 12]}
W = (3.5, 4.0)
LIMIT = 0.5

def series(n):
    with open(os.path.join(REPO, "results/2026-12-03/r1/lab-c/%03d.json" % n)) as f:
        res = json.load(f)
    assert res["status"] == "ok", res.get("reason")
    out = {}
    for s in res["samples"]:
        p = s["particles"]
        out[round(s["t"], 6)] = math.dist(p[0]["pos"], p[1]["pos"])
    return out

for name, runs in GROUPS.items():
    ser = {n: series(n) for n in runs}
    common = set.intersection(*[set(s) for s in ser.values()])
    win = sorted(t for t in common if W[0] - 1e-9 <= t <= W[1] + 1e-9)
    spread = {t: max(s[t] for s in ser.values()) - min(s[t] for s in ser.values()) for t in win}
    tmax = max(spread, key=spread.get)
    t_end = max(common)
    print("%s: runs %s, common times in W %d" % (name, runs, len(win)))
    print("  Spread_W = %.3f at t = %.4f (limit %.2f); reproducible: %s" % (spread[tmax], tmax, LIMIT, spread[tmax] <= LIMIT))
    print("  separation at t = %.3f: %s" % (t_end, ", ".join("%.3f" % ser[n][t_end] for n in runs)))
