# Windowed RMSE/L of the P-0036 pair-summed law for today's r1 runs and the r3 T30 reference (003).
# Usage: python3 window_profile_2026-12-11.py <repo_root>   (numpy; do not use -I)
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import importlib.util
spec = importlib.util.spec_from_file_location("sc", os.path.join(os.path.dirname(os.path.abspath(__file__)), "score_2026-12-11_r1.py"))
sc = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0], sys.argv[1]]
spec.loader.exec_module(sc)
L = 10.0
WIN = [(0, 5), (5, 10), (10, 15), (15, 20), (20, 25), (25, 30)]
def profile(day, rnd, rid):
    sc.DAY, sc.RND = day, rnd
    req, res = sc.load(rid)
    setup = req["setup"]
    times = np.array([s["t"] for s in res["samples"]])
    meas = np.array([[q["pos"] for q in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]])
    pred = sc.predict_path(setup, list(times))
    err2 = np.sum((pred - meas) ** 2, axis=(1, 2)) / meas.shape[1] / 2  # mean squared per coordinate
    out = []
    for a, b in WIN:
        m = (times > a + 1e-9) & (times <= b + 1e-9)
        if m.sum() == 0:
            out.append("   -  ")
            continue
        out.append(f"{math.sqrt(err2[m].mean())/L:.4f}")
    allr = math.sqrt(err2.mean()) / L
    return out, allr, ''.join(p["species"] for p in setup["particles"]), setup["duration"]
rows = [("2026-12-11", "r1", f"{i:03d}") for i in range(1, 9)] + [("2026-12-10", "r3", "003"), ("2026-12-10", "r3", "004"), ("2026-12-10", "r3", "001")]
print(f"{'run':28s} {'spec':5s} {'T':>4s}  " + "  ".join(f"{a:>2d}-{b:<2d}" for a, b in WIN) + "   all")
for day, rnd, rid in rows:
    w, allr, s, T = profile(day, rnd, rid)
    print(f"{day}/{rnd}/{rid:<8s}      {s:5s} {T:4.0f}  " + "  ".join(f"{x:>6s}" for x in w) + f"   {allr:.4f}")
