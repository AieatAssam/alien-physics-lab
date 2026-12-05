"""Judge-style RMSE/L of P-0042's own predict() against my own lab-b runs (lab-b, 2026-12-05).

Usage: python3 -I judge_P0042_2026-12-05.py <repo_root> <suffix> [<suffix> ...]
RMSE over all samples, particles and coordinates, divided by chamber side L = 10.
Null = zero-force (constant positions at the initial positions, velocities zero).
"""
import importlib.util
import json
import math
import os
import sys

root = sys.argv[1]
suffixes = sys.argv[2:]
spec = importlib.util.spec_from_file_location("p0042", os.path.join(root, "papers", "P-0042", "model.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
L = 10.0


def rmse_over_L(pred, meas):
    s, m = 0.0, 0
    for P, M in zip(pred, meas):
        for a, b in zip(P, M):
            for k in range(2):
                s += (a[k] - b[k]) ** 2
                m += 1
    return math.sqrt(s / m) / L


for suf in suffixes:
    req = json.load(open(os.path.join(root, "requests", suf + ".json")))
    res = json.load(open(os.path.join(root, "results", suf + ".json")))
    setup = req["setup"]
    parts = setup["particles"]
    pos0 = [p["pos"] for p in parts]
    d0 = math.dist(pos0[0], pos0[1])
    in_dom = all(p["species"] == "B" for p in parts) and len(parts) <= 2 and 0.95 - 1e-9 <= d0 <= 1.05 + 1e-9
    try:
        pred = mod.predict(setup)
        pred_pos = [[p["pos"] for p in s["particles"]] for s in pred]
        meas_pos = [[p["pos"] for p in s["particles"]] for s in res["samples"]]
        n = min(len(pred_pos), len(meas_pos))
        judged = rmse_over_L(pred_pos[1:n], meas_pos[1:n])
        null = rmse_over_L([pos0] * (n - 1), meas_pos[1:n])
        status = "ok"
    except Exception as e:  # predict() refusal
        judged = float("nan")
        null = float("nan")
        status = "ERROR: " + str(e)[:80]
    print(suf, "r0", round(d0, 4), "in_domain", in_dom, "judged", round(judged, 5), "null", round(null, 5), status)
