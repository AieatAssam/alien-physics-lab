"""Spread across identical crowd repeats (2026-12-30 r3/001-004), full run.

Usage: python3 -I crowd_repeat_spread_2026-12-31.py <repo> <result-json>...
For each sample time, prints the pairwise-RMSE (per particle, / L=10) of each
run against the run mean, and the max particle displacement spread.
"""
import json, math, sys

repo, paths = sys.argv[1], sys.argv[2:]
L = 10.0

def load(rel):
    d = json.load(open(f"{repo}/{rel}"))
    return {round(s["t"], 6): [p["pos"] for p in s["particles"]] for s in d["samples"]}

runs = [load(p) for p in paths]
common = sorted(set.intersection(*[set(r) for r in runs]))
print("t      rms_dev_from_mean/L   max_particle_spread")
for t in common[::max(1, len(common)//30)]:
    pos = [r[t] for r in runs]
    n = len(pos[0])
    mean = [[sum(p[i][k] for p in pos)/len(pos) for k in range(2)] for i in range(n)]
    dev2 = 0.0
    spread = 0.0
    for i in range(n):
        for p in pos:
            dev2 += (p[i][0]-mean[i][0])**2 + (p[i][1]-mean[i][1])**2
        spread = max(spread, max(math.dist(p[i], q[i]) for p in pos for q in pos))
    rms = math.sqrt(dev2/(len(pos)*n*2))/L
    print(f"{t:6.2f} {rms:12.4f} {spread:20.3f}")
