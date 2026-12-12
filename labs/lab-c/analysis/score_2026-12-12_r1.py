# Score lab-c 2026-12-12 r1 research runs (001 B-C staggered at speed 0.3; 003 A,B,C layout at speed 0.3).
# Usage: python3 score_2026-12-12_r1.py <repo_root> <scorer_path>   (needs numpy; do not use -I)
# Reuses the P-0036 pair-summed integrator from labs/lab-c/analysis/score_2026-12-11_r3.py.
import sys, importlib.util, math
import numpy as np
root, scorer = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("sc", scorer)
sc = importlib.util.module_from_spec(spec)
sys.argv = [scorer, root]
spec.loader.exec_module(sc)
sc.DAY, sc.RND = "2026-12-12", "r1"
L = 10.0
for rid in ["001", "003"]:
    req, res = sc.load(rid)
    setup = req["setup"]
    times = [s["t"] for s in res["samples"]]
    meas = np.array([[q["pos"] for q in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]])
    sp = [p["species"] for p in setup["particles"]]
    print(f"== {req['request_id']} species={''.join(sp)} T={setup['duration']} cost={res['cost']}")
    sc.pair_report(meas, times, sp)
    pred = sc.predict_path(setup, times)
    err = pred - meas
    print(f"   full RMSE/L={math.sqrt(np.mean(err**2))/L:.4f}  (falsifier 0.012)")
    wins = []
    for a in range(0, 30, 5):
        m = (np.array(times) > a) & (np.array(times) <= a + 5) if a else (np.array(times) <= 5)
        wins.append(f"{a}-{a+5}:{math.sqrt(np.mean(err[m]**2))/L:.4f}")
    print("   windows " + " ".join(wins))
    pred_min = min(min(math.dist(pred[k, i], pred[k, j]) for k in range(len(times)))
                   for i in range(len(sp)) for j in range(i + 1, len(sp)))
    print(f"   predicted min pair sep = {pred_min:.3f}")
