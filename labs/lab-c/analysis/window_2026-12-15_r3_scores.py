# Pre-registered reading for 2026-12-15 r3 (see labs/lab-c/analysis/prereg_2026-12-15_r3.txt).
# RMSE/L over the pre-registered window (t <= w) for each run, plus the full-run RMSE/L for 010.
# Usage: /tmp/labvenv/bin/python -I window_2026-12-15_r3_scores.py <repo_root>
import sys, os, importlib.util, math
import numpy as np
REPO = sys.argv[1]
_a = list(sys.argv)
spec = importlib.util.spec_from_file_location("h", os.path.join(REPO, "labs/lab-c/analysis/score_2026-12-11_r3.py"))
sys.argv = [_a[0], REPO]
h = importlib.util.module_from_spec(spec); spec.loader.exec_module(h)
DAY, RND = "2026-12-15", "r3"
WIN = {"001": 0.8, "002": 0.8, "003": 0.8, "004": 0.8, "005": 0.8, "006": 0.25,
       "007": 1.0, "008": 1.0, "009": 1.0, "010": None, "011": 1.0}   # None = full run
for rid, w in WIN.items():
    req, res = h.load(rid) if False else (None, None)
    req = __import__("json").load(open(os.path.join(REPO, f"requests/{DAY}/{RND}/lab-c/{rid}.json")))
    res = __import__("json").load(open(os.path.join(REPO, f"results/{DAY}/{RND}/lab-c/{rid}.json")))
    setup = req["setup"]
    times = [s["t"] for s in res["samples"]]
    meas = np.array([[q["pos"] for q in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]])
    if w is None:
        ts = times
    else:
        ts = [t for t in times if t <= w + 1e-9]
    k = len(ts)
    s2 = dict(setup); s2["duration"] = ts[-1] if ts else 0
    pred = h.predict_path(s2, ts)
    err = pred - meas[:k]
    rm = math.sqrt(np.mean(err ** 2)) / h.L
    lab = "full" if w is None else f"t<={w}"
    print(f"{rid} n={len(setup['particles'])} {''.join(p['species'] for p in setup['particles'])} window {lab}: RMSE/L={rm:.4f}  (falsifier threshold {0.012 + 0.8*0.012:.4f} for 0.8x; 0.012 base)")
