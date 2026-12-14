# Score lab-c 2026-12-14 r1 runs 001-003 (short-range replicate, A-C r1, B-C r2) against P-0036.
# Usage: python3 score_2026-12-14_r1.py <repo_root>
import sys, importlib.util, math
import numpy as np
root = sys.argv[1]
scorer = root + "/labs/lab-c/analysis/score_2026-12-11_r3.py"
spec = importlib.util.spec_from_file_location("sc", scorer)
sc = importlib.util.module_from_spec(spec)
sys.argv = [scorer, root]
spec.loader.exec_module(sc)
sc.DAY, sc.RND = "2026-12-14", "r1"
L = 10.0
for rid in ["001", "002", "003"]:
    req, res = sc.load(rid)
    setup = req["setup"]
    times = [s["t"] for s in res["samples"]]
    meas = np.array([[q["pos"] for q in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]])
    sp = [p["species"] for p in setup["particles"]]
    print(f"== {req['request_id']} species={''.join(sp)} T={setup['duration']} cost={res['cost']}")
    sc.pair_report(meas, times, sp)
    pred = sc.predict_path(setup, times)
    err = pred - meas
    print(f"   full RMSE/L={math.sqrt(np.mean(err**2))/L:.4f} (falsifier 0.012)")
    for tc_ in [0.25, 0.5, 0.75, 1.0]:
        k = min(range(len(times)), key=lambda k: abs(times[k] - tc_))
        print(f"   t={times[k]:.3f} RMSE/L={math.sqrt(np.mean(err[k]**2))/L:.4f}")
    # per-particle error at t=1
    k = len(times) - 1
    print("   end: meas " + str(meas[k].round(3).tolist()) + " pred " + str(pred[k].round(3).tolist()))
