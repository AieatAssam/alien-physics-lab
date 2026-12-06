"""Review check for P-0043 (lab-a) using lab-vernier's own request ids.

Reads the paper's model.py (imports only math), predicts each cited run from its request setup,
and compares to the tracker positions in the matching result file.

Judged error: RMSE over all particles, samples and both coordinates, divided by chamber side L = 10.
Null: the same predictor with the pair force table set to zero (free flight with walls).

Usage: python3 -I review_p0043.py <repo_root> <model.py> <request_id> [<request_id> ...]
"""
import importlib.util
import json
import math
import os
import sys

repo, model_path, ids = sys.argv[1], sys.argv[2], sys.argv[3:]
spec = importlib.util.spec_from_file_location("p0043", model_path)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
L = 10.0


def load(rid):
    date, rnd, lab, num = rid.split("/")
    req = json.load(open(os.path.join(repo, "requests", date, rnd, lab, num + ".json")))
    res = json.load(open(os.path.join(repo, "results", date, rnd, lab, num + ".json")))
    return req, res


def rmse_over(pred, meas):
    se, n = 0.0, 0
    minsep_meas = float("inf")
    for ps, ms in zip(pred, meas):
        for p, m in zip(ps["particles"], ms["particles"]):
            for k in range(2):
                se += (p["pos"][k] - m["pos"][k]) ** 2
                n += 1
        pos = [m["pos"] for m in ms["particles"]]
        for i in range(len(pos)):
            for j in range(i + 1, len(pos)):
                minsep_meas = min(minsep_meas, math.dist(pos[i], pos[j]))
    return math.sqrt(se / n) / L, minsep_meas


print("request              T     N  species      r0_range      rmse/L  null/L  min_meas_sep  n_samp")
for rid in ids:
    req, res = load(rid)
    setup = req["setup"]
    species = "".join(p["species"] for p in setup["particles"])
    d = [math.dist(setup["particles"][i]["pos"], setup["particles"][j]["pos"])
         for i in range(len(setup["particles"])) for j in range(i + 1, len(setup["particles"]))]
    try:
        pred = mod.predict(setup)
    except ValueError as e:
        print(rid, "REFUSED:", e)
        continue
    meas = res["samples"]
    # align on sample index; both use t = i * dt
    n = min(len(pred), len(meas))
    e, minsep = rmse_over(pred[:n], meas[:n])
    saved = list(mod.K_TAB)
    mod.K_TAB = (0.0, 0.0, 0.0, 0.0, 0.0)
    null_pred = mod.predict(setup)
    mod.K_TAB = tuple(saved)
    e0, _ = rmse_over(null_pred[:n], meas[:n])
    print(f"{rid:20s} {setup['duration']:5.1f} {len(setup['particles']):2d}  {species:10s}  "
          f"{min(d):.2f}-{max(d):.2f}   {e:.4f}  {e0:.4f}  {minsep:.3f}        {n}")
