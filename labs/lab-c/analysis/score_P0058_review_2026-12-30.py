"""Score lab-c review runs 2026-12-30/r2/lab-c/009-013 against P-0058 predict() (lab-a).

RMSE/L = sqrt(mean over samples, particles, coords of squared error) / L, L = 10.
Domain check: one particle, species in A,B,C, duration <= 30.
Usage: python3 -I score_P0058_review_2026-12-30.py <repo_root>
"""
import importlib.util
import json
import math
import os
import sys

root = sys.argv[1]
L = 10.0
RUNS = ["009", "010", "011", "012", "013"]
DATE, RND, LAB = "2026-12-30", "r2", "lab-c"

spec = importlib.util.spec_from_file_location(
    "p0058", os.path.join(root, "papers", "P-0058", "model.py"))
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)


def load(path):
    with open(path) as f:
        return json.load(f)


def score(req, res):
    setup = req["setup"]
    parts = setup["particles"]
    in_dom = (len(parts) == 1 and parts[0]["species"] in ("A", "B", "C")
              and setup["duration"] <= 30.0)
    pred = model.predict(setup)
    pred_by_t = {round(s["t"], 6): s for s in pred}
    sq_all = n_all = 0
    sq_t2 = n_t2 = 0
    worst = (0.0, None)
    matched = 0
    for s in res["samples"]:
        t = round(s["t"], 6)
        if t not in pred_by_t:
            continue
        matched += 1
        p = pred_by_t[t]["particles"][0]["pos"]
        m = s["particles"][0]["pos"]
        d2 = (p[0] - m[0]) ** 2 + (p[1] - m[1]) ** 2
        sq_all += d2
        n_all += 2
        if t <= 2.0 + 1e-9:
            sq_t2 += d2
            n_t2 += 2
        if math.sqrt(d2) > worst[0]:
            worst = (math.sqrt(d2), t)
    return {
        "in_domain": in_dom,
        "n_samples": len(res["samples"]),
        "n_matched": matched,
        "rmse_L_full": round(math.sqrt(sq_all / n_all) / L, 4),
        "rmse_L_t_le_2": round(math.sqrt(sq_t2 / n_t2) / L, 4) if n_t2 else None,
        "max_abs_err": round(worst[0], 3),
        "max_err_at_t": worst[1],
    }


for r in RUNS:
    req = load(os.path.join(root, "requests", DATE, RND, LAB, f"{r}.json"))
    res = load(os.path.join(root, "results", DATE, RND, LAB, f"{r}.json"))
    print(r, json.dumps(score(req, res)))
