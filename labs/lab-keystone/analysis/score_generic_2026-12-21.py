"""Score a paper's predict() on given requests (lab-keystone, round 3, 2026-12-21).

Usage: PYTHONDONTWRITEBYTECODE=1 python3 -I score_generic_2026-12-21.py <repo_root> <paper_id> <req_path> [<req_path> ...]
  req_path: path relative to repo root, e.g. requests/2026-12-21/r2/lab-keystone/001.json
  Results are read from results/<same date/round/lab/nnn>.json.

Error = RMSE over (sample, particle, coordinate) between predict() and measured tracker positions, divided by L = 10.
Also reports min measured pair separation, the initial pair separations, and whether predict() refused the setup.
Probe mode: PROBE_NMAX=<n> raises N_MAX and PROBE_DOM=lo,hi resets the separation domain (out-of-domain probes, not claim checks).
"""
import importlib.util
import json
import math
import os
import sys

root = sys.argv[1]
paper = sys.argv[2]
req_paths = sys.argv[3:]
L = 10.0

spec = importlib.util.spec_from_file_location("paper_model", os.path.join(root, "papers", paper, "model.py"))
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)
if os.environ.get("PROBE_NMAX") and hasattr(model, "N_MAX"):
    model.N_MAX = int(os.environ["PROBE_NMAX"])
if os.environ.get("PROBE_DOM"):
    lo, hi = os.environ["PROBE_DOM"].split(",")
    model.DOM_LO, model.DOM_HI = float(lo), float(hi)

for rp in req_paths:
    req = json.load(open(os.path.join(root, rp)))
    rs = rp.replace("requests/", "results/", 1)
    res = json.load(open(os.path.join(root, rs)))
    setup = req["setup"]
    sp = "".join(p["species"] for p in setup["particles"])
    init_seps = [round(math.dist(setup["particles"][i]["pos"], setup["particles"][j]["pos"]), 3)
                 for i in range(len(setup["particles"])) for j in range(i + 1, len(setup["particles"]))]
    try:
        pred = {round(s["t"], 9): s["particles"] for s in model.predict(setup)}
    except ValueError as e:
        print(req["request_id"], sp, "REFUSED:", e)
        continue
    sq, nn, min_sep = 0.0, 0, float("inf")
    worst_t, worst = None, -1.0
    for s in res["samples"]:
        t = round(s["t"], 9)
        meas = s["particles"]
        for a in range(len(meas)):
            for b in range(a + 1, len(meas)):
                min_sep = min(min_sep, math.dist(meas[a]["pos"], meas[b]["pos"]))
        if t not in pred:
            continue
        for i, p in enumerate(meas):
            for k in (0, 1):
                d2 = (pred[t][i]["pos"][k] - p["pos"][k]) ** 2
                sq += d2
                nn += 1
        if t > 0 and sq / max(nn, 1) > worst:
            worst, worst_t = sq / max(nn, 1), t
    err = math.sqrt(sq / nn) / L
    print(json.dumps({
        "request_id": req["request_id"],
        "species": sp,
        "n": len(setup["particles"]),
        "T": setup["duration"],
        "init_pair_seps": init_seps,
        "init_speeds": [round(math.hypot(*p["vel"]), 3) for p in setup["particles"]],
        "measured_min_pair_sep": round(min_sep, 3),
        "rmse_over_L": round(err, 4),
        "status": res.get("status"),
        "cost": res.get("cost"),
    }))
