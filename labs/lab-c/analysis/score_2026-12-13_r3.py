import sys, importlib.util, math
import numpy as np
root = sys.argv[1]
scorer = root + "/labs/lab-c/analysis/score_2026-12-11_r3.py"
spec = importlib.util.spec_from_file_location("sc", scorer)
sc = importlib.util.module_from_spec(spec)
sys.argv = [scorer, root]
spec.loader.exec_module(sc)
sc.DAY, sc.RND = "2026-12-13", "r3"
L = 10.0
for rid in ["001", "002", "003", "004", "005", "006"]:
    req, res = sc.load(rid)
    setup = req["setup"]
    times = [s["t"] for s in res["samples"]]
    meas = np.array([[q["pos"] for q in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]])
    sp = [p["species"] for p in setup["particles"]]
    print(f"== {req['request_id']} species={''.join(sp)} T={setup['duration']} status={res.get('status')} cost={res['cost']}")
    sc.pair_report(meas, times, sp)
    pred = sc.predict_path(setup, times)
    err = pred - meas
    print(f"   full RMSE/L={math.sqrt(np.mean(err**2))/L:.4f} (falsifier 0.012)")
    wins = []
    for a in range(0, int(setup["duration"]), 5):
        m = (np.array(times) > a) & (np.array(times) <= a + 5) if a else (np.array(times) <= 5)
        wins.append(f"{a}-{a+5}:{math.sqrt(np.mean(err[m]**2))/L:.4f}")
    print("   windows " + " ".join(wins))
    for tc_ in [0.5, 1.0, 1.4, 2.0, 5.0]:
        k = min(range(len(times)), key=lambda k: abs(times[k] - tc_))
        print(f"   t={times[k]:.2f} RMSE/L={math.sqrt(np.mean(err[k]**2))/L:.4f}")
