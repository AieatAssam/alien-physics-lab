"""Score lab-vernier 2026-12-16/r3 pre-registered runs 001-005 against the frozen charge-mass model.

Bars and windows were fixed in the notebook before results (pre-reg table). Pooled RMSE / L (L = 10).
Contact carve-out: a run is excluded from its verdict if any pair comes within 1.0 inside its window.
Reads the model from labs/lab-vernier/analysis (read-only) and writes nothing.
"""
import importlib.util
import json
import math
import os

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
MODEL_PATH = os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py")
RES_DIR = os.path.join(REPO, "results/2026-12-16/r3/lab-vernier")
REQ_DIR = os.path.join(REPO, "requests/2026-12-16/r3/lab-vernier")
L = 10.0
BAR = 0.02

# id: (window tmax, label)  -- from the pre-registration table
PREREG = {
    "001": 1.5, "002": 1.5, "003": 3.0, "004": 3.0, "005": 3.0,
}

spec = importlib.util.spec_from_file_location("cm", MODEL_PATH)
cm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cm)


def window_stats(pred, meas, tmax):
    se, n, min_sep = 0.0, 0, float("inf")
    for p, m in zip(pred, meas):
        if m["t"] > tmax + 1e-9:
            break
        ps = m["particles"]
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                min_sep = min(min_sep, math.dist(ps[i]["pos"], ps[j]["pos"]))
        for a, b in zip(p["particles"], ps):
            for k in range(2):
                se += (a["pos"][k] - b["pos"][k]) ** 2
                n += 1
    rmse = math.sqrt(se / n) / L if n else float("nan")
    return rmse, min_sep


def score(n):
    rid = "2026-12-16/r3/lab-vernier/" + n
    req = json.load(open(os.path.join(REQ_DIR, n + ".json")))
    res = json.load(open(os.path.join(RES_DIR, n + ".json")))
    pred = cm.predict(req["setup"])
    meas = res["samples"]
    assert len(pred) == len(meas), (rid, len(pred), len(meas))
    tmax = PREREG[n]
    rmse, min_sep = window_stats(pred, meas, tmax)
    rmse_full, _ = window_stats(pred, meas, 1e9)
    carve = min_sep < 1.0
    if carve:
        verdict = "carve-out (contact in window): no verdict"
    elif rmse <= BAR:
        verdict = "PASS"
    else:
        verdict = "FAIL"
    return {
        "id": rid,
        "window_t<=": tmax,
        "rmse_window": round(rmse, 4),
        "rmse_full": round(rmse_full, 4),
        "min_sep_window": round(min_sep, 3),
        "verdict": verdict,
    }


if __name__ == "__main__":
    for n in ["001", "002", "003", "004", "005"]:
        print(json.dumps(score(n)))
