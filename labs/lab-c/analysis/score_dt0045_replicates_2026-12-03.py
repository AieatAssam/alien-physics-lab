"""Pre-registered scorer for the dt 0.0045 post-contact group (lab-c), written from the rule in
labs/lab-c/NOTEBOOK.md ("Round-3 filings", research account 009-012) before these results were read.

Group: A at (2.5, 5.0) and (7.5, 5.0), at rest, tracker, T 4.0, dt 0.0045.
  Runs: 2026-12-01/r1/lab-c/005-008 (round 1) + 2026-12-01/r3/lab-c/009-012 (round 3), eight runs.
Window W = t in [3.5, 4.0]. Spread(t) = max over runs of measured pair separation minus min over runs.
Spread_W = max over common t in W of Spread(t).
Rule: Spread_W <= 0.5 -> dt 0.0045 group reproducible (supports round-1 label).
      Spread_W > 0.5  -> round-1 label refuted (as the rule states).
Power caveat from the notebook: one outlier in six in each earlier group; reported, not used to change the verdict.
Read-only on the repo. Run with python3 -I.
"""
import json, math, os

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
W_LO, W_HI = 3.5, 4.0
LIMIT = 0.5
RUNS = [("2026-12-01", "r1", n) for n in range(5, 9)] + [("2026-12-01", "r3", n) for n in range(9, 13)]


def load(kind, date, rnd, n):
    with open(os.path.join(REPO, kind, date, rnd, "lab-c", "%03d.json" % n)) as f:
        return json.load(f)


def setup_key(s):
    return (tuple((p["species"], tuple(p["pos"]), tuple(p["vel"])) for p in s["particles"]),
            s["duration"], s["sample_dt"])


ref = None
series = []
for date, rnd, n in RUNS:
    req = load("requests", date, rnd, n)
    res = load("results", date, rnd, n)
    assert res["status"] == "ok", (rnd, n)
    k = setup_key(req["setup"])
    if ref is None:
        ref = k
    assert k == ref, "setup mismatch in %s/%s/%03d" % (date, rnd, n)
    assert abs(req["setup"]["sample_dt"] - 0.0045) < 1e-12 and req["setup"]["duration"] == 4.0
    sep = {}
    for s in res["samples"]:
        p = s["particles"]
        sep[round(s["t"], 6)] = math.dist(p[0]["pos"], p[1]["pos"])
    series.append(((rnd, n), sep))

common = set(series[0][1].keys())
for _, sep in series[1:]:
    common &= set(sep.keys())
win = sorted(t for t in common if W_LO - 1e-9 <= t <= W_HI + 1e-9)
spread = {t: max(s[t] for _, s in series) - min(s[t] for _, s in series) for t in win}
tmax = max(spread, key=spread.get)
print("runs: %d (setups identical: True)" % len(series))
print("common times in W: %d" % len(win))
print("Spread_W = %.3f at t = %.4f (limit %.2f)" % (spread[tmax], tmax, LIMIT))
print("reproducible under rule: %s" % (spread[tmax] <= LIMIT))
print()
t_end = max(common)
print("per-run separation at t = %.3f:" % t_end)
for key, s in series:
    print("  %s/%03d: %.3f" % (key[0], key[1], s[t_end]))
print()
# Per-run max deviation from the group median within W, to show which run drives Spread_W.
import statistics
print("per-run deviation from the window median (max over W):")
for key, s in series:
    dev = max(abs(s[t] - statistics.median([q[t] for _, q in series])) for t in win)
    print("  %s/%03d: %.3f" % (key[0], key[1], dev))
