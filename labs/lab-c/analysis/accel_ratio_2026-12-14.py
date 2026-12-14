# Early relative-acceleration ratio: measured / P-0036 predicted, for short-range runs.
# Fit d(t)=d0 + 0.5*a*t^2 + j*t^3/6 on the tracker separation vector, t<=T_FIT, rest start.
# Usage: python3 accel_ratio_2026-12-14.py <repo_root>
import sys, importlib.util, math
import numpy as np
root = sys.argv[1]
scorer = root + "/labs/lab-c/analysis/score_2026-12-11_r3.py"
spec = importlib.util.spec_from_file_location("sc", scorer)
sc = importlib.util.module_from_spec(spec)
sys.argv = [scorer, root]
spec.loader.exec_module(sc)
T_FIT = 0.3
runs = [("2026-12-14", "r1", "001"), ("2026-12-14", "r1", "002"), ("2026-12-14", "r1", "003"),
        ("2026-12-13", "r3", "005"), ("2026-12-13", "r3", "006")]
for day, rnd, rid in runs:
    sc.DAY, sc.RND = day, rnd
    req, res = sc.load(rid)
    setup = req["setup"]
    sp = [p["species"] for p in setup["particles"]]
    s = [x for x in res["samples"] if x["t"] <= T_FIT + 1e-9]
    t = np.array([x["t"] for x in s])
    meas = np.array([[q["pos"] for q in sorted(x["particles"], key=lambda q: q["id"])] for x in s])
    d = meas[:, 1] - meas[:, 0]           # separation vector (C or A minus first)
    d0 = np.array(setup["particles"][1]["pos"]) - np.array(setup["particles"][0]["pos"])
    # Model: d(t) = d0 + 0.5 a t^2 + j t^3/6 ; solve linear LS for a, j (x and y together)
    X = np.column_stack([0.5 * t**2, t**3 / 6.0])
    rhs = (d - d0)
    coef, *_ = np.linalg.lstsq(X, rhs, rcond=None)
    a_meas = coef[0]                       # relative accel vector (pos1 - pos0 direction)
    # P-0036 predicted relative accel at t=0
    pos = np.array([p["pos"] for p in setup["particles"]], float)
    acc = sc.accel(pos, sp)
    a_pred = acc[1] - acc[0]
    along = float(a_meas @ a_pred / (a_pred @ a_pred))
    r0 = float(np.linalg.norm(d0))
    print(f"{day}/{rnd}/{rid} {''.join(sp)} r0={r0:.3f}: |a_pred|={np.linalg.norm(a_pred):.2f} "
          f"a_meas.a_pred/|a_pred|^2 = {along:.3f}  (1 = P-0036 holds)  "
          f"perp={float(np.linalg.norm(a_meas - along*a_pred)):.2f}")
