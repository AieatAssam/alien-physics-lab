"""Plumbline: pre-registered model prediction for the grant proposal (16 B at rest, 4x4 grid spacing 2.5, T = 10).
Uses the charge-mass N-body model (labs/lab-a/analysis/nbody_charge_2026-11-29.py) with P-0029 table; B-B g = q_B^2 = 0.25, m_B = 0.72.
Prints the minimum pair separation along the prediction and the first time it falls below 0.5.
Run: python3 -I grant_B16_pred_2026-11-30.py <repo_root> <site-packages dir>
"""
import importlib.util, math, os, sys
ROOT = sys.argv[1]
sys.path.insert(0, sys.argv[2])
import numpy as np  # noqa: E402
spec = importlib.util.spec_from_file_location("nb", os.path.join(ROOT, "labs/lab-a/analysis/nbody_charge_2026-11-29.py"))
nb = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0], ROOT, sys.argv[2]]
spec.loader.exec_module(nb)
x0 = [[1.25 + 2.5 * i, 1.25 + 2.5 * j] for j in range(4) for i in range(4)]
sp = ["B"] * 16
traj = nb.run_model(x0, sp, 10.0, 0.05)
mins = []
for k, P in enumerate(traj):
    d = min(math.dist(P[a], P[b]) for a in range(16) for b in range(a + 1, 16))
    mins.append((k * 0.05, d))
print("first t with min pair < 0.5:", next((t for t, d in mins if d < 0.5), None))
print("min pair over [0,2]:", round(min(d for t, d in mins if t <= 2.0), 3))
print("min pair over [0,10] (model, may be unresolved after collapse):", round(min(d for _, d in mins), 4))
print("samples:", [(round(t, 2), round(d, 3)) for t, d in mins[::20]])
