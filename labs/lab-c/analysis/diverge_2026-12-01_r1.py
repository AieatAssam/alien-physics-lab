"""Descriptive (not part of the pre-registered verdict): first time the pair-separation spread across a group exceeds 0.5,
and spread at fixed times. Reads 2026-12-01/r1/lab-c results 001-008."""
import json, math, os
REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
def seps(n):
    res = json.load(open(os.path.join(REPO, "results/2026-12-01/r1/lab-c", "%03d.json" % n)))
    return {round(s["t"], 6): math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"]) for s in res["samples"]}
for name, ids in [("dt0.003", [1, 2, 3, 4]), ("dt0.0045", [5, 6, 7, 8])]:
    ss = {n: seps(n) for n in ids}
    common = sorted(set.intersection(*[set(s) for s in ss.values()]))
    first = None
    for t in common:
        sp = max(ss[n][t] for n in ids) - min(ss[n][t] for n in ids)
        if sp > 0.5:
            first = t; break
    row = []
    for T in [0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0]:
        t = min(common, key=lambda x: abs(x - T))
        row.append("t%.1f:%.2f" % (t, max(ss[n][t] for n in ids) - min(ss[n][t] for n in ids)))
    print(name, "first spread>0.5 at t =", first, "|", " ".join(row))
    # sep traces at t=2.0 and t=4.0
    for T in [1.0, 2.0, 3.0, 4.0]:
        t = min(common, key=lambda x: abs(x - T))
        print("   t=%.2f " % t + " ".join("%03d:%.3f" % (n, ss[n][t]) for n in ids))
