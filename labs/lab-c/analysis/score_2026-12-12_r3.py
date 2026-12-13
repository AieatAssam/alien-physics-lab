# Score lab-c 2026-12-12 r3 research runs 001-011 against the P-0036 pair-summed law.
# Usage: python3 score_2026-12-12_r3.py <repo_root>   (needs numpy)
# Integrator reused from labs/lab-c/analysis/score_2026-12-11_r3.py (loaded as a module).
import sys, importlib.util, math
import numpy as np
root = sys.argv[1]
scorer = root + "/labs/lab-c/analysis/score_2026-12-11_r3.py"
spec = importlib.util.spec_from_file_location("sc", scorer)
sc = importlib.util.module_from_spec(spec)
sys.argv = [scorer, root]
spec.loader.exec_module(sc)
sc.DAY, sc.RND = "2026-12-12", "r3"
L = 10.0
for rid in ["001", "002", "003", "004", "005", "006", "007", "008", "009", "010", "011"]:
    req, res = sc.load(rid)
    setup = req["setup"]
    times = [s["t"] for s in res["samples"]]
    meas = np.array([[q["pos"] for q in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]])
    sp = [p["species"] for p in setup["particles"]]
    vmax = max(math.hypot(*p["vel"]) for p in setup["particles"])
    print(f"== {req['request_id']} species={''.join(sp)} n={len(sp)} T={setup['duration']} vmax={vmax:.2f} "
          f"status={res.get('status')} cost={res['cost']} events={len(res.get('events', []))}")
    sc.pair_report(meas, times, sp)
    pred = sc.predict_path(setup, times)
    err = pred - meas
    print(f"   full RMSE/L={math.sqrt(np.mean(err**2))/L:.4f} (falsifier 0.012)")
    wins = []
    for a in range(0, int(setup["duration"]), 5):
        m = (np.array(times) > a) & (np.array(times) <= a + 5) if a else (np.array(times) <= 5)
        wins.append(f"{a}-{a+5}:{math.sqrt(np.mean(err[m]**2))/L:.4f}")
    print("   windows " + " ".join(wins))
    for tc_ in [0.5, 1.0, 1.4, 2.0]:
        k = min(range(len(times)), key=lambda k: abs(times[k] - tc_))
        print(f"   t={times[k]:.2f} RMSE/L={math.sqrt(np.mean(err[k]**2))/L:.4f}")
