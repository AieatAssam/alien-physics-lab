"""Contact summary for two-particle at-rest runs (round 3 close-range designs, 2026-12-07/r3 001-008).

For each run: initial tracker separation, minimum tracker separation and its time (t <= 0.3),
maximum separation after the minimum (rebound), and last separation at t = 0.3.
Reads results and requests only. Pure stdlib.

Usage: python3 -I contact_summary_2026-12-08.py <results_dir> <requests_dir> <run ids...>
"""
import json
import math
import os
import sys

res_dir, req_dir, runs = sys.argv[1], sys.argv[2], sys.argv[3:]

for run in runs:
    res = json.load(open(os.path.join(res_dir, run + ".json")))
    req = json.load(open(os.path.join(req_dir, run + ".json")))
    species = "".join(p["species"] for p in req["setup"]["particles"])
    ser = [(s["t"], math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"]))
           for s in res["samples"] if s["t"] <= 0.3]
    d0 = sum(d for _, d in ser[:20]) / 20
    tmin, dmin = min(ser, key=lambda x: x[1])
    rebound = max(d for t, d in ser if t > tmin)
    print(f"{run} {species} d0~{d0:.3f} min {dmin:.3f} at t={tmin:.3f} "
          f"rebound_max {rebound:.3f} last {ser[-1][1]:.3f}")
