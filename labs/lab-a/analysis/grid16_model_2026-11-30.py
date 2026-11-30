"""Plumbline: compare the charge-mass N-body model (labs/lab-a/analysis/nbody_charge_2026-11-29.py, P-0029 table)
with the 2026-11-29 grant runs r3/001, r3/002 (mixed, replicate) and r3/005 (all A) on the 4x4 grid, T = 2.
Reports RMSE/L over windows of time, so the close-range part is separated from the pre-collapse part.
Run: python3 -I grid16_model_2026-11-30.py <repo_root> <site-packages dir>
"""
import importlib.util, json, math, os, sys
ROOT = sys.argv[1]
sys.path.insert(0, sys.argv[2])
import numpy as np  # noqa: E402
spec = importlib.util.spec_from_file_location("nb", os.path.join(ROOT, "labs/lab-a/analysis/nbody_charge_2026-11-29.py"))
nb = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0], ROOT, sys.argv[2]]
spec.loader.exec_module(nb)
L = 10.0
for num in ["001", "002", "005"]:
    req = json.load(open(os.path.join(ROOT, f"requests/2026-11-29/r3/lab-a/{num}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/2026-11-29/r3/lab-a/{num}.json")))
    s = req["setup"]
    sp = [p["species"] for p in s["particles"]]
    x0 = [p["pos"] for p in s["particles"]]
    T, dt = s["duration"], s["sample_dt"]
    pred = nb.run_model(x0, sp, T, dt)
    rows = []
    for k, smp in enumerate(res["samples"]):
        meas = np.array([p["pos"] for p in smp["particles"]])
        rows.append((smp["t"], float(np.sum((meas - pred[k]) ** 2)), meas.size))
    for lo, hi in [(0, 0.5), (0.5, 1.0), (1.0, 1.5), (1.5, 2.01)]:
        sel = [r for r in rows if lo <= r[0] < hi]
        if not sel:
            continue
        se = sum(r[1] for r in sel); c = sum(r[2] for r in sel)
        print(f"{num} window [{lo},{hi}) n={len(sel)} RMSE/L={math.sqrt(se/c)/L:.4f}")
    se = sum(r[1] for r in rows); c = sum(r[2] for r in rows)
    print(f"{num} whole RMSE/L={math.sqrt(se/c)/L:.4f}")
