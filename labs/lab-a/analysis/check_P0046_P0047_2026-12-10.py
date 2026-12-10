"""Check P-0046 (B-B [7,9]) predict() against its cited evidence runs. (P-0047 withdrawn before filing.)
Run: python3 -I out/labs/lab-a/analysis/check_P0046_P0047_2026-12-10.py
"""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
L = 10.0
EV = {
 "P-0046": ["2026-12-09/r3/lab-a/%03d" % i for i in range(1, 9)] + ["2026-12-08/r3/lab-a/005", "2026-12-08/r3/lab-a/006",
          "2026-12-09/r2/lab-a/005", "2026-12-09/r2/lab-a/006", "2026-12-07/r3/lab-a/003", "2026-12-07/r3/lab-a/004",
          "2026-12-07/r3/lab-a/009", "2026-12-07/r3/lab-a/010"],
 }
def load(paper):
    spec = importlib.util.spec_from_file_location(paper, os.path.join(ROOT, f"out/papers/{paper}/model.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
def rmse_over_L(pred, meas):
    s = n = 0
    for pp, mm in zip(pred, meas):
        for a, b in zip(pp, mm):
            s += (a[0]-b[0])**2 + (a[1]-b[1])**2; n += 2
    return math.sqrt(s/n)/L
for paper, rids in EV.items():
    m = load(paper)
    for rid in rids:
        req = json.load(open(os.path.join(ROOT, f"requests/{rid[:-4]}/{rid[-3:]}.json")))
        res = json.load(open(os.path.join(ROOT, f"results/{rid[:-4]}/{rid[-3:]}.json")))
        try:
            pred = m.predict(req["setup"])
        except ValueError as e:
            print(paper, rid, "REFUSED", e); continue
        meas = sorted(res["samples"], key=lambda s: s["t"])
        pp = [[p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in pred]
        mm = [[p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in meas]
        print(paper, rid, "T=", req["setup"]["duration"], "RMSE/L %.4f" % rmse_over_L(pp, mm), "n", len(pp), len(mm))
