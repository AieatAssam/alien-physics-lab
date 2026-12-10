# Validates papers/P-0047 predict() (out/papers/P-0047/model.py) against lab-c's own A-C runs.
# Usage: python3 check_P0047_2026-12-10.py <repo_root>   (numpy for the arrays only)
import importlib.util, json, math, os, sys, time
import numpy as np
ROOT = sys.argv[1]
spec = importlib.util.spec_from_file_location("p47", os.path.join(ROOT, "out/papers/P-0047/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
CASES = [
    ("in-domain", "2026-12-09", "r2", "003"),   # r0 4.05, speed 0.3 tangential, T30
    ("in-domain", "2026-12-09", "r3", "001"),   # r0 4.0, speed 1.5 head-on, T4
    ("in-domain", "2026-12-10", "r2", "002"),   # r0 6.33, speed 1.5 staggered, T4
    ("in-domain", "2026-12-10", "r2", "006"),   # r0 6.33, speed 1.5 staggered, T10
    ("outside (r0 3.5)", "2026-12-06", "r2", "001"),
    ("outside (r0 3.5)", "2026-12-05", "r3", "002"),
    ("outside (r0 3.5)", "2026-12-05", "r3", "005"),
]
for tag, day, rnd, rid in CASES:
    req = json.load(open(os.path.join(ROOT, f"requests/{day}/{rnd}/lab-c/{rid}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/{day}/{rnd}/lab-c/{rid}.json")))
    t0 = time.time()
    try:
        pred = m.predict(req["setup"])
    except ValueError as e:
        r0o = math.dist(req["setup"]["particles"][0]["pos"], req["setup"]["particles"][1]["pos"])
        print(f"{rid} {day}/{rnd} {tag}: refused by predict() ({e}); r0={r0o:.2f}")
        continue
    dtm = time.time() - t0
    P = np.array([[q["pos"] for q in sorted(s["particles"], key=lambda q: q["id"])] for s in pred])
    M = np.array([[q["pos"] for q in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]])
    assert P.shape == M.shape, (P.shape, M.shape)
    err = P - M
    r = math.sqrt(np.mean(err ** 2)) / 10.0
    t = np.array([s["t"] for s in res["samples"]])
    k4 = t <= 4.0 + 1e-9
    sp = [p["species"] for p in req["setup"]["particles"]]
    r0 = math.dist(req["setup"]["particles"][0]["pos"], req["setup"]["particles"][1]["pos"])
    vmax = max(math.hypot(*p["vel"]) for p in req["setup"]["particles"])
    print(f"{rid} {day}/{rnd} {tag}: {''.join(sp)} r0={r0:.2f} vmax={vmax:.1f} T={req['setup']['duration']} "
          f"RMSE/L all={r:.4f} t<=4={math.sqrt(np.mean(err[k4]**2))/10:.4f} predict_time={dtm:.2f}s")
