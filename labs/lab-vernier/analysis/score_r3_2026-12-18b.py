"""Score lab-vernier 2026-12-18/r3 runs 001-005 against the pre-registered bars (prereg_r3_2026-12-18.json).

Frozen model: charge_mass_model_2026-12-14.py. Pooled RMSE / L (L = 10). Bar 0.02.
Windows from the pre-registration: 001 full run (onset check), 002 and 005 T 1.5, 003 and 004 T 1.0.
Contact carve-out: a run gets no verdict if any pair is inside 1.0 within its window.
For 001 also reports the first data sub-1 approach and the first instantaneous miss (RMSE/L > 0.02).
Read-only: writes nothing.
"""
import importlib.util
import json
import math
import os

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
MODEL_PATH = os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py")
RES_DIR = os.path.join(REPO, "results/2026-12-18/r3/lab-vernier")
REQ_DIR = os.path.join(REPO, "requests/2026-12-18/r3/lab-vernier")
L = 10.0
BAR = 0.02
WINDOW = {"001": 20.0, "002": 1.5, "003": 1.0, "004": 1.0, "005": 1.5}

spec = importlib.util.spec_from_file_location("cm", MODEL_PATH)
cm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cm)


def pair_min_sep(ps):
    return min(math.dist(ps[i]["pos"], ps[j]["pos"])
               for i in range(len(ps)) for j in range(i + 1, len(ps)))


def window_rmse(pred, meas, tmax):
    se, n, min_sep = 0.0, 0, float("inf")
    for p, m in zip(pred, meas):
        if m["t"] > tmax + 1e-9:
            break
        ps = m["particles"]
        min_sep = min(min_sep, pair_min_sep(ps))
        for a, b in zip(p["particles"], ps):
            for k in range(2):
                se += (a["pos"][k] - b["pos"][k]) ** 2
                n += 1
    return (math.sqrt(se / n) / L if n else float("nan")), min_sep


def sample_rmse(p, m):
    se, n = 0.0, 0
    for a, b in zip(p["particles"], m["particles"]):
        for k in range(2):
            se += (a["pos"][k] - b["pos"][k]) ** 2
            n += 1
    return math.sqrt(se / n) / L


def score(n):
    req = json.load(open(os.path.join(REQ_DIR, n + ".json")))
    res = json.load(open(os.path.join(RES_DIR, n + ".json")))
    pred = cm.predict(req["setup"])
    meas = res["samples"]
    assert len(pred) == len(meas), (n, len(pred), len(meas))
    tmax = WINDOW[n]
    rmse, min_sep = window_rmse(pred, meas, tmax)
    out = {
        "id": "2026-12-18/r3/lab-vernier/" + n,
        "window_t_le": tmax,
        "rmse_over_L": round(rmse, 4),
        "min_sep_in_window": round(min_sep, 3),
    }
    if min_sep < 1.0:
        out["verdict"] = "carve-out (contact in window): no verdict"
    else:
        out["verdict"] = "PASS" if rmse <= BAR else "FAIL"
    if n == "001":
        first_sub1 = next((m["t"] for m in meas if pair_min_sep(m["particles"]) < 1.0), None)
        first_miss = next((p["t"] for p, m in zip(pred, meas) if sample_rmse(p, m) > BAR), None)
        out["data_first_sub1_t"] = first_sub1
        out["first_miss_t"] = first_miss
        if first_sub1 is not None and first_miss is not None:
            out["lag"] = round(first_miss - first_sub1, 3)
    return out


if __name__ == "__main__":
    for n in ["001", "002", "003", "004", "005"]:
        print(json.dumps(score(n)))
