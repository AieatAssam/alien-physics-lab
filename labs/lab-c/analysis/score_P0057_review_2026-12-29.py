"""Score lab-c round-2 review runs 010-014 against P-0057 predict() (lab-keystone).

RMSE/L = sqrt(mean over samples, particles, coords of squared error) / L, L = 10.
Also reports min pairwise separation at t=0 (domain check: 3.5 <= r <= 9) and
the error at t <= 2 and t <= 10 for the same runs.

Usage: python3 -I score_P0057_review_2026-12-29.py <repo_root>
"""
import importlib.util
import json
import math
import os
import sys

root = sys.argv[1]
L = 10.0
RUNS = ["010", "011", "012", "013", "014"]
DATE_ROUND = ("2026-12-29", "r2")
LAB = "lab-c"

spec = importlib.util.spec_from_file_location(
    "p0057", os.path.join(root, "papers", "P-0057", "model.py"))
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)


def load(path):
    with open(path) as f:
        return json.load(f)


def score(req, res):
    setup = req["setup"]
    parts = setup["particles"]
    seps = [math.dist(parts[i]["pos"], parts[j]["pos"])
            for i in range(len(parts)) for j in range(i + 1, len(parts))]
    in_dom = (all(3.5 - 1e-9 <= s <= 9.0 + 1e-9 for s in seps)
              and 1 <= len(parts) <= 4
              and all(p["species"] in "ABC" for p in parts))
    pred = model.predict(setup)
    pred_by_t = {round(s["t"], 6): s for s in pred}
    sq_all, n_all = 0.0, 0
    sq_t2, n_t2 = 0.0, 0
    sq_t10, n_t10 = 0.0, 0
    worst = (0.0, None)
    for s in res["samples"]:
        t = round(s["t"], 6)
        if t not in pred_by_t:
            continue
        p = pred_by_t[t]
        for k, mp in enumerate(s["particles"]):
            pp = p["particles"][k]["pos"]
            d2 = (pp[0] - mp["pos"][0]) ** 2 + (pp[1] - mp["pos"][1]) ** 2
            sq_all += d2
            n_all += 2
            if t <= 2.0 + 1e-9:
                sq_t2 += d2
                n_t2 += 2
            if t <= 10.0 + 1e-9:
                sq_t10 += d2
                n_t10 += 2
            if math.sqrt(d2) > worst[0]:
                worst = (math.sqrt(d2), t)
    return {
        "in_domain": in_dom,
        "min_sep0": round(min(seps), 3),
        "max_sep0": round(max(seps), 3),
        "rmse_L_full": round(math.sqrt(sq_all / n_all) / L, 4),
        "rmse_L_t_le_2": round(math.sqrt(sq_t2 / n_t2) / L, 4) if n_t2 else None,
        "rmse_L_t_le_10": round(math.sqrt(sq_t10 / n_t10) / L, 4) if n_t10 else None,
        "max_abs_err": round(worst[0], 3),
        "max_err_at_t": worst[1],
        "n_samples": len(res["samples"]),
    }


for r in RUNS:
    rid = f"{DATE_ROUND[0]}/{DATE_ROUND[1]}/{LAB}/{r}"
    req_path = os.path.join(root, "requests", DATE_ROUND[0], DATE_ROUND[1], LAB, f"{r}.json")
    res_path = os.path.join(root, "results", DATE_ROUND[0], DATE_ROUND[1], LAB, f"{r}.json")
    req, res = load(req_path), load(res_path)
    out = score(req, res)
    out["request_id"] = rid
    out["status"] = res.get("status", "ok")
    out["n_particles"] = len(req["setup"]["particles"])
    out["species"] = "".join(p["species"] for p in req["setup"]["particles"])
    out["duration"] = req["setup"]["duration"]
    print(json.dumps(out))
