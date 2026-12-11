# Check out/papers/P-0048/model.py against lab-c runs (tracker RMSE/L, reviewer-style).
# Usage: python3 check_P0048_2026-12-11.py <repo_root> <model.py>   (numpy; do not use -I)
import sys, json, math, importlib.util, os
import numpy as np
root, mpath = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("m48", mpath)
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
L = 10.0
RUNS = [("2026-12-11", "r1", f"{i:03d}") for i in (1, 2, 4, 5, 7, 8)] + \
       [("2026-12-10", "r3", x) for x in ("001", "002", "004", "010", "011")]
for day, rnd, rid in RUNS:
    d = os.path.join(root, "requests", day, rnd, "lab-c"); r = os.path.join(root, "results", day, rnd, "lab-c")
    req = json.load(open(os.path.join(d, rid + ".json"))); res = json.load(open(os.path.join(r, rid + ".json")))
    setup = req["setup"]
    sp = "".join(p["species"] for p in setup["particles"])
    try:
        pred = mod.predict(setup)
    except ValueError as e:
        print(day, rnd, rid, sp, "REFUSED:", e); continue
    meas = np.array([[q["pos"] for q in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]])
    pr = np.array([[q["pos"] for q in s["particles"]] for s in pred])
    t = np.array([s["t"] for s in res["samples"]])
    err = pr - meas
    e2 = np.sum(err ** 2, axis=(1, 2)) / 4.0
    r0 = math.dist(setup["particles"][0]["pos"], setup["particles"][1]["pos"])
    m15 = t <= 15 + 1e-9
    print(f"{day}/{rnd}/{rid} {sp} r0={r0:.2f} T={setup['duration']:.0f} RMSE/L all={math.sqrt(e2.mean())/L:.4f} "
          f"t<=15={math.sqrt(e2[m15].mean())/L:.4f} t<=5={math.sqrt(e2[t<=5+1e-9].mean())/L:.4f} "
          f"max_t={t[-1]}")
