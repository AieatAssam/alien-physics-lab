# Windowed RMSE/L of the P-0036 pair-summed law vs lab-c 2026-12-11 r3 research runs (001,002,004,006).
# Reuses the integrator from score_2026-12-11_r2.py (copied to /tmp/lc/score_r3.py). Usage: python3 window_r3_2026-12-12.py <repo_root> <scorer_path>
import sys, importlib.util, math, json, os
import numpy as np
root, scorer = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("sc", scorer); sc = importlib.util.module_from_spec(spec); spec.loader.exec_module(sc)
L = 10.0
for rid in ["001", "002", "004", "006"]:
    req, res = sc.load(rid)
    setup = req["setup"]
    samples = res["samples"]
    times = [s["t"] for s in samples]
    meas = np.array([[q["pos"] for q in sorted(s["particles"], key=lambda q: q["id"])] for s in samples])
    pred = sc.predict_path(setup, times)
    err = pred - meas
    per = np.sqrt(np.mean(err**2, axis=(1, 2))) / L
    wins = []
    for a in range(0, 30, 5):
        m = (np.array(times) > a) & (np.array(times) <= a + 5) if a else (np.array(times) <= 5)
        wins.append(f"{a}-{a+5}:{math.sqrt(np.mean(err[m]**2))/L:.4f}")
    print(f"{req['request_id']} n={len(setup['particles'])} " + " ".join(wins))
    # per-particle error at the end
    pp = np.sqrt(np.mean(err[np.array(times) > 20]**2, axis=0)) / L
    print("   late(t>20) per-particle RMSE/L:", [round(float(x), 4) for x in np.sqrt(np.sum(pp**2, axis=1))])
    # first time per-step error exceeds 0.012
    k = next((k for k in range(len(times)) if per[k] > 0.012), None)
    print("   first t with instantaneous RMSE/L > 0.012:", None if k is None else times[k])
