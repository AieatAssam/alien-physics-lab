"""Diagnostic (not part of the verdict rule): where does P-0044 fail on our in-domain runs?

For each in-domain run cited in the P-0044 review (2026-12-06/r2/lab-c/004, 006, 007),
compute RMSE/L of P-0044 predict() over (a) the full run and (b) the window before the
first MEASURED pair separation drops below 0.5 (pre-contact window).
Reports also the time of first measured sep < 5 and of first sep < 0.5.

Usage: python3 -I window_P0044_contact_2026-12-07.py <repo_root>
"""
import importlib.util
import itertools
import json
import math
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
L = 10.0
spec = importlib.util.spec_from_file_location(
    "p0044", os.path.join(ROOT, "papers", "P-0044", "model.py"))
p0044 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p0044)

for n in ["004", "006", "007"]:
    req = json.load(open(os.path.join(ROOT, "requests/2026-12-06/r2/lab-c", n + ".json")))
    res = json.load(open(os.path.join(ROOT, "results/2026-12-06/r2/lab-c", n + ".json")))
    pred = p0044.predict(req["setup"])
    sq_all = n_all = sq_pre = n_pre = 0
    t5 = t05 = None
    pre_open = True
    for ps, ms in zip(pred, res["samples"]):
        k = len(ps["particles"])
        pm = [math.dist(ms["particles"][i]["pos"], ms["particles"][j]["pos"])
              for i, j in itertools.combinations(range(k), 2)]
        if t5 is None and min(pm) < 5.0:
            t5 = ms["t"]
        if t05 is None and min(pm) < 0.5:
            t05 = ms["t"]
            pre_open = False
        for i in range(k):
            for c in range(2):
                e = ps["particles"][i]["pos"][c] - ms["particles"][i]["pos"][c]
                sq_all += e * e
                n_all += 1
                if pre_open:
                    sq_pre += e * e
                    n_pre += 1
    print(json.dumps({
        "run": n,
        "species": "".join(p["species"] for p in req["setup"]["particles"]),
        "rmse_full": round(math.sqrt(sq_all / n_all) / L, 5),
        "rmse_pre_contact_window": round(math.sqrt(sq_pre / n_pre) / L, 5) if n_pre else None,
        "first_meas_below_5_at_t": t5,
        "first_meas_below_0.5_at_t": t05,
    }))
