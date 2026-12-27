"""Pre-registration: P-0055 predicted trajectory for requests 2026-12-27/r3/lab-keystone 001 and 002.
Records predicted min pairwise separation and first time any pair is below 2.5 (clean test threshold).
Run: python3 -B -I preregister_3body_2026-12-27.py
"""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p0055", os.path.join(ROOT, "papers/P-0055/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for k in ["001", "002"]:
    setup = json.load(open(os.path.join(ROOT, "out/requests/2026-12-27/r3/lab-keystone", k + ".json")))["setup"]
    pred = m.predict(setup)
    best, tbest, first = 1e9, None, None
    for s in pred:
        ps = s["particles"]
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                d = math.dist(ps[i]["pos"], ps[j]["pos"])
                if d < best: best, tbest = d, s["t"]
                if d < 2.5 and first is None: first = s["t"]
    print(f"{k}: predicted min sep {best:.3f} at t={tbest}; first pair below 2.5 at t={first}")
