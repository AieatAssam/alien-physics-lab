"""Check P-0045 predict() against its cited B-B evidence runs and in-domain inputs.
Run: python3 -I out/labs/lab-a/analysis/check_P0045_2026-12-09.py
"""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p45", os.path.join(ROOT, "out/papers/P-0045/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
L = 10.0
EVIDENCE = ["2026-12-07/r3/lab-a/003", "2026-12-07/r3/lab-a/004", "2026-12-07/r3/lab-a/009",
            "2026-12-07/r3/lab-a/010", "2026-12-08/r3/lab-a/005", "2026-12-08/r3/lab-a/006",
            "2026-12-09/r2/lab-a/005", "2026-12-09/r2/lab-a/006"]

def rmse_over_L(pred, meas):
    s = n = 0
    for pp, mm in zip(pred, meas):
        for a, b in zip(pp, mm):
            s += (a[0]-b[0])**2 + (a[1]-b[1])**2; n += 2
    return math.sqrt(s/n)/L

for rid in EVIDENCE:
    req = json.load(open(os.path.join(ROOT, f"requests/{rid[:-4]}/{rid[-3:]}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/{rid[:-4]}/{rid[-3:]}.json")))
    pred = m.predict(req["setup"])
    meas = sorted(res["samples"], key=lambda s: s["t"])
    pp = [[p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in pred]
    mm = [[p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in meas]
    print(rid, "T=", req["setup"]["duration"], "RMSE/L %.4f" % rmse_over_L(pp, mm), "n", len(pp), len(mm))
