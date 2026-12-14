# Fit a single multiplier s on the P-0036 K(r) table (held for all r) to each short-range run, t<=1.
# Usage: python3 kscale_fit_2026-12-14.py <repo_root>
import sys, importlib.util, math
import numpy as np
root = sys.argv[1]
scorer = root + "/labs/lab-c/analysis/score_2026-12-11_r3.py"
spec = importlib.util.spec_from_file_location("sc", scorer)
sc = importlib.util.module_from_spec(spec)
sys.argv = [scorer, root]
spec.loader.exec_module(sc)
K0 = sc.K
L = 10.0
TMAX = 1.0
runs = [("2026-12-14", "r1", "001"), ("2026-12-14", "r1", "002"), ("2026-12-14", "r1", "003"),
        ("2026-12-13", "r3", "005"), ("2026-12-13", "r3", "006")]
grid = [0.5, 0.6, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 1.0, 1.05, 1.1]
for day, rnd, rid in runs:
    sc.DAY, sc.RND = day, rnd
    req, res = sc.load(rid)
    setup = req["setup"]
    times = [s["t"] for s in res["samples"] if s["t"] <= TMAX + 1e-9 and s["t"] > 0]
    meas = np.array([[q["pos"] for q in sorted(s["particles"], key=lambda q: q["id"])]
                     for s in res["samples"] if s["t"] <= TMAX + 1e-9 and s["t"] > 0])
    sp = [p["species"] for p in setup["particles"]]
    best = None
    row = []
    for s_ in grid:
        sc.K = (lambda r, s_=s_: s_ * K0(r))
        pred = sc.predict_path(setup, times)
        e = math.sqrt(np.mean((pred - meas) ** 2)) / L
        row.append(f"{s_:.2f}:{e:.4f}")
        if best is None or e < best[1]:
            best = (s_, e)
    sc.K = K0
    print(f"{day}/{rnd}/{rid} {''.join(sp)}: best scale {best[0]:.2f} RMSE/L {best[1]:.4f} | " + " ".join(row))
