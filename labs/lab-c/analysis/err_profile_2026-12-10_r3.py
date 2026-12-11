# Error profile in time for round-3 runs 003 (A-C speed 1.5, T30), 013 (A-A) and 014 (C-C).
# Usage: python3 err_profile_2026-12-10_r3.py <repo_root>   (needs numpy)
import json, math, sys, os
import numpy as np
sys.argv = sys.argv[:2]
ROOT = sys.argv[1]
spec_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "score_2026-12-10_r3.py")
import importlib.util
spec = importlib.util.spec_from_file_location("sc", spec_path)
sc = importlib.util.module_from_spec(spec)
sys.argv = [spec_path, ROOT]
spec.loader.exec_module(sc)
for rid in ["003", "013", "014"]:
    req, res = sc.load(rid)
    setup = req["setup"]
    times = [s["t"] for s in res["samples"]]
    meas = np.array([[q["pos"] for q in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]])
    pred = sc.predict_path(setup, times)
    print(f"== {req['request_id']} species={''.join(p['species'] for p in setup['particles'])}")
    for w0, w1 in [(0, 2), (2, 4), (4, 6), (6, 8), (8, 10), (10, 15), (15, 20), (20, 25), (25, 30)]:
        m = [k for k, t in enumerate(times) if w0 < t <= w1 + 1e-9]
        if not m:
            continue
        e = pred[m] - meas[m]
        rm = math.sqrt(np.mean(e ** 2)) / sc.L
        sepm = np.mean([math.dist(meas[k, 0], meas[k, 1]) for k in m])
        sepp = np.mean([math.dist(pred[k, 0], pred[k, 1]) for k in m])
        print(f"   t in ({w0:>2},{w1:>2}]  RMSE/L={rm:.4f}  mean sep meas={sepm:.2f} law={sepp:.2f}")
