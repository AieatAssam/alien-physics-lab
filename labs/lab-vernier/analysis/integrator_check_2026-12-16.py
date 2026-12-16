"""Free check: does the frozen charge-mass model's RK4 step H explain the late multi-body miss?

Compares pooled window RMSE/L (L = 10) for H = 0.002 (frozen) against H = 0.0005 on already-scored runs.
No new experiments. Windows: t<=1.5, t<=3, full. Runs with a pair inside 1.0 during the window are flagged
(contact carve-out, notebook rule 10).
"""
import importlib.util
import json
import math
import os

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
MODEL = os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py")
spec = importlib.util.spec_from_file_location("cm", MODEL)
cm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cm)
L = 10.0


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


def min_pair_sep_in(meas, tmax):
    best = 1e9
    for m in meas:
        if m["t"] > tmax + 1e-9:
            break
        ps = [q["pos"] for q in m["particles"]]
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                best = min(best, math.dist(ps[i], ps[j]))
    return best


RUNS = [
    ("r3/002 ABC tri 3.5 rest", "2026-12-15/r3/lab-vernier/002"),
    ("r3/003 ABC tri 3.5 moving", "2026-12-15/r3/lab-vernier/003"),
    ("r3/004 ABCB square 3.5 rest", "2026-12-15/r3/lab-vernier/004"),
    ("r3/010 B-B sep3 rest", "2026-12-15/r3/lab-vernier/010"),
    ("r3/011 C-C sep3 rest", "2026-12-15/r3/lab-vernier/011"),
    ("r3/012 A-A sep3 rest", "2026-12-15/r3/lab-vernier/012"),
    ("r2/002 B-B sep4.5 rest", "2026-12-16/r2/lab-vernier/002"),
    ("r2/003 C-C sep4.5 rest", "2026-12-16/r2/lab-vernier/003"),
]

for label, rid in RUNS:
    req = json.load(open(os.path.join(REPO, "requests", rid + ".json")))
    res = json.load(open(os.path.join(REPO, "results", rid + ".json")))
    out = {"run": label}
    for H in (0.002, 0.0005):
        cm.H = H
        pred = cm.predict(req["setup"])
        out["H%g" % H] = {
            "t<=1.5": round(window_rmse(pred, res["samples"], 1.5), 4),
            "t<=3": round(window_rmse(pred, res["samples"], 3.0), 4),
            "full": round(window_rmse(pred, res["samples"], 1e9), 4),
        }
    out["min_sep_t<=3"] = round(min_pair_sep_in(res["samples"], 3.0), 3)
    print(json.dumps(out))
