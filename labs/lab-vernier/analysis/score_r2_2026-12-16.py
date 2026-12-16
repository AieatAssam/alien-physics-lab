"""Score lab-vernier 2026-12-16/r2 same-species sep-4.5 runs (001-004) against the frozen charge-mass model.

Pooled RMSE over (sample, particle, coordinate), divided by L = 10. Windows: t<=1.5, t<=3, full.
Pre-registered bar (notebook, written before results): RMSE/L <= 0.02 by t<=3.
"""
import importlib.util
import json
import math
import os

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
MODEL_PATH = os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py")
RES_DIR = os.path.join(REPO, "results/2026-12-16/r2/lab-vernier")
REQ_DIR = os.path.join(REPO, "requests/2026-12-16/r2/lab-vernier")
L = 10.0

spec = importlib.util.spec_from_file_location("cm", MODEL_PATH)
cm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cm)


def window_rmse(pred, meas, tmax):
    se, n = 0.0, 0
    for p, m in zip(pred, meas):
        if m["t"] > tmax + 1e-9:
            break
        for a, b in zip(p["particles"], m["particles"]):
            for k in range(2):
                se += (a["pos"][k] - b["pos"][k]) ** 2
                n += 1
    return math.sqrt(se / n) / L if n else float("nan")


def score(rid):
    req = json.load(open(os.path.join(REQ_DIR, rid + ".json")))
    res = json.load(open(os.path.join(RES_DIR, rid + ".json")))
    pred = cm.predict(req["setup"])
    meas = res["samples"]
    # Check samples align in time with the prediction
    assert len(pred) == len(meas), (len(pred), len(meas))
    # pairwise min separation along the run (contact carve-out check)
    min_sep = min(
        math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"]) for s in meas
    )
    return {
        "id": rid,
        "t<=1.5": round(window_rmse(pred, meas, 1.5), 4),
        "t<=3": round(window_rmse(pred, meas, 3.0), 4),
        "full": round(window_rmse(pred, meas, 1e9), 4),
        "min_sep": round(min_sep, 3),
        "cost": res["cost"],
    }


if __name__ == "__main__":
    for n in ["001", "002", "003", "004"]:
        rid = "2026-12-16/r2/lab-vernier/" + n
        r = score(n)
        print(json.dumps(r))
