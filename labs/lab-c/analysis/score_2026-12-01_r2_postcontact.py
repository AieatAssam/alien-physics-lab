"""Pre-registered scorer for 2026-12-01 post-contact reproducibility (lab-c, round 3 session).

Rule (from labs/lab-c/NOTEBOOK.md, round-2 filings, written before results were read):
  Setup for all runs: A at (2.5, 5.0) and (7.5, 5.0), at rest, tracker, T 4.0.
  Groups:
    dt002: 2026-12-01/r2/lab-c/004-009 (dt 0.002, six replicates)
    dt003: 2026-12-01/r1/lab-c/001-004 (dt 0.003) + 2026-12-01/r2/lab-c/010-011 (dt 0.003), six runs
  Window W = t in [3.5, 4.0]. Spread(t) = max over runs of pair separation minus min over runs,
  using measured tracker positions. Spread_W = max over t in W of Spread(t).
  H-random (post-contact outcome not a function of the request):
    supported if Spread_W(dt002) > 0.5.
  H-dt-grid (outcome fixed by dt, reproducible within dt):
    supported if Spread_W(dt002) <= 0.5 AND |mean sep(dt002, t=4.0) - mean sep(dt003, t=4.0)| > 1.0.
  Otherwise inconclusive. The rule does not assume either hypothesis.

Read-only on the repo; writes nothing. Run with python3 -I.
"""
import json, math, os

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
DATE = "2026-12-01"
W_LO, W_HI = 3.5, 4.0
SPREAD_LIMIT = 0.5
MEAN_DIFF_LIMIT = 1.0

GROUPS = {
    "dt002": [("r2", n) for n in range(4, 10)],
    "dt003": [("r1", n) for n in range(1, 5)] + [("r2", 10), ("r2", 11)],
}


def load(rnd, n):
    path = os.path.join(REPO, "results", DATE, rnd, "lab-c", "%03d.json" % n)
    with open(path) as f:
        return json.load(f)


def sep_series(res):
    """Map t (rounded to 6 dp) -> measured pair separation."""
    out = {}
    for s in res["samples"]:
        p = s["particles"]
        out[round(s["t"], 6)] = math.dist(p[0]["pos"], p[1]["pos"])
    return out


series = {g: [sep_series(load(r, n)) for (r, n) in runs] for g, runs in GROUPS.items()}

# Time grid: use the times common to all runs in a group.
def common_times(group_runs):
    keys = None
    for s in group_runs:
        k = set(s.keys())
        keys = k if keys is None else keys & k
    return sorted(keys)

results = {}
for g, runs in series.items():
    ts = common_times(runs)
    win = [t for t in ts if W_LO - 1e-9 <= t <= W_HI + 1e-9]
    spread = {t: max(r[t] for r in runs) - min(r[t] for r in runs) for t in win}
    spread_max_t = max(spread, key=spread.get)
    t_end = max(ts)
    mean_end = sum(r[t_end] for r in runs) / len(runs)
    results[g] = {
        "n_runs": len(runs),
        "n_common_times": len(ts),
        "window_points": len(win),
        "spread_W": spread[spread_max_t],
        "spread_W_at_t": spread_max_t,
        "t_end": t_end,
        "mean_sep_end": mean_end,
    }
    print("group %s: runs=%d common_times=%d window_points=%d" % (g, len(runs), len(ts), len(win)))
    print("  Spread_W = %.3f at t = %.3f" % (results[g]["spread_W"], spread_max_t))
    print("  mean sep at t = %.3f: %.3f" % (t_end, mean_end))
    # Per-run separation at the window end, for transparency.
    print("  per-run sep at t=%.3f: %s" % (t_end, ", ".join("%.3f" % r[t_end] for r in runs)))

d002 = results["dt002"]
d003 = results["dt003"]
mean_diff = d002["mean_sep_end"] - d003["mean_sep_end"]
h_random = d002["spread_W"] > SPREAD_LIMIT
h_dt_grid = (d002["spread_W"] <= SPREAD_LIMIT) and (abs(mean_diff) > MEAN_DIFF_LIMIT)
print()
print("mean sep difference dt002 - dt003 at t = %.3f: %.3f" % (d002["t_end"], mean_diff))
print("H-random supported: %s" % h_random)
print("H-dt-grid supported: %s" % h_dt_grid)
if h_random:
    verdict = "H-random supported"
elif h_dt_grid:
    verdict = "H-dt-grid supported"
else:
    verdict = "inconclusive"
print("verdict: %s" % verdict)
