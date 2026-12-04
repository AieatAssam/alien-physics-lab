#!/usr/bin/env python3
"""Review of P-0042 (lab-vernier) from lab-a's own review-account runs 2026-12-04/r2/lab-a/001-005.

Judge-style check: RMSE between predict(setup) positions and measured tracker positions, divided by L = 10.
Domain check: predict() raises ValueError outside the claim's domain; also checked here: species B only,
two particles, at rest, every pairwise distance in [0.95, 1.05], duration <= 0.3.
Bar: 3 x predicted_error = 3 x 0.007 = 0.021.

Run: python3 -I review_P0042_2026-12-04.py <repo_root>
"""
import importlib.util
import itertools
import json
import math
import os
import sys

import numpy as np

ROOT = sys.argv[1]
L = 10.0
BAR = 3 * 0.007
spec = importlib.util.spec_from_file_location(
    "p0042", os.path.join(ROOT, "papers", "P-0042", "model.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

for i in range(1, 6):
    rid = "%03d" % i
    req = json.load(open(os.path.join(ROOT, "requests", "2026-12-04", "r2", "lab-a", rid + ".json")))
    res = json.load(open(os.path.join(ROOT, "results", "2026-12-04", "r2", "lab-a", rid + ".json")))
    assert res["status"] == "ok", res
    parts = req["setup"]["particles"]
    dists = [math.dist(a["pos"], b["pos"]) for a, b in itertools.combinations(parts, 2)]
    species = "".join(p["species"] for p in parts)
    in_r = all(0.95 <= d <= 1.05 for d in dists)
    try:
        pred = mod.predict(req["setup"])
    except ValueError as e:
        print(rid, "OUT OF DOMAIN:", e)
        continue
    P = np.array([[p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in pred])
    X = np.array([[p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]])
    m = min(len(P), len(X))
    err = float(np.sqrt(np.mean((P[:m] - X[:m]) ** 2)) / L)
    # zero-force null for context: particles held at their initial positions
    Z = np.array([[p["pos"] for p in parts]] * m)
    null = float(np.sqrt(np.mean((Z - X[:m]) ** 2)) / L)
    print("%s species=%s r0=%.4f in_r=%s T=%.2f n_pred=%d n_meas=%d RMSE/L=%.5f null=%.5f  %s" % (
        rid, species, dists[0], in_r, req["setup"]["duration"], len(P), len(X), err, null,
        "<= bar" if err <= BAR else "ABOVE bar"))
