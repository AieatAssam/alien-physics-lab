"""Plumbline: score results/2026-11-30/r1/lab-a/001-006 (six pairs at separation 7, T = 4, tracker, dt 0.005).
Model: F = g * K(r) / r^2.5 along the line of centres, equal and opposite; a_i = F / m_i; m = {A 1, B 0.72, C 0.42}.
K = P-0037 nodes on [2.5, 9] (same as mass_scale_scan_2026-11-30.py). Free: g per run.
Pre-registered g (charge law q = {A 1, B 0.5, C -0.5}): AB +0.50, AC -0.50, BC -0.25, BB +0.25, AA +1.00, CC +0.25 (or +0.30).
Window: pre-contact (measured separation > 3.0). sigma 0.05 per coordinate, 1-sigma from delta chi2 = 1.
Run: python3 -I score_r1_charge_2026-11-30.py <repo_root>
"""
import json, math, os, sys
import numpy as np
ROOT = sys.argv[1]
WIN = 3.0
R_T = np.array([2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0])
K_T = np.array([16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624])
MASS = {"A": 1.0, "B": 0.72, "C": 0.42}
SIG = 0.05
def K(r):
    return float(np.interp(r, R_T, K_T))
def traj(x0, m, g, T, dt):
    x = np.array(x0, float); v = np.zeros((2, 2))
    def acc(x):
        d = x[1] - x[0]; r = math.hypot(*d)
        F = g * K(r) / r ** 2.5 * d / r
        return np.array([F / m[0], -F / m[1]])
    out = [x.copy()]
    for _ in range(int(round(T / dt))):
        h = dt
        k1x, k1v = v, acc(x)
        x2, v2 = x + h/2*k1x, v + h/2*k1v; k2x, k2v = v2, acc(x2)
        x3, v3 = x + h/2*k2x, v + h/2*k2v; k3x, k3v = v3, acc(x3)
        x4, v4 = x + h*k3x, v + h*k3v; k4x, k4v = v4, acc(x4)
        x = x + h/6*(k1x+2*k2x+2*k3x+k4x); v = v + h/6*(k1v+2*k2v+2*k3v+k4v)
        out.append(x.copy())
    return out
PRED = {"AB": 0.5, "AC": -0.5, "BC": -0.25, "BB": 0.25, "CC": 0.25, "AA": 1.0}
for n in range(1, 7):
    rid = f"2026-11-30/r1/lab-a/{n:03d}"
    req = json.load(open(os.path.join(ROOT, "requests", rid.replace("2026-11-30", "2026-11-30") + ".json")))
    res = json.load(open(os.path.join(ROOT, "results", rid + ".json")))
    sp = "".join(p["species"] for p in req["setup"]["particles"])
    x0 = [p["pos"] for p in req["setup"]["particles"]]
    T, dt = req["setup"]["duration"], req["setup"]["sample_dt"]
    m = [MASS[p["species"]] for p in req["setup"]["particles"]]
    meas = []
    for s in res["samples"]:
        P = np.array([p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])])
        if s["t"] > 0 and math.dist(P[0], P[1]) > WIN:
            meas.append((s["t"], P))
    grid = np.linspace(-1.2, 1.6, 281)
    ndt = min(dt, 0.005)
    chis = []
    for g in grid:
        tr = traj(x0, m, g, T, ndt)
        c = 0.0
        for t, P in meas:
            k = int(round(t / ndt))
            if k < len(tr):
                c += float(np.sum((P - tr[k]) ** 2)) / SIG ** 2
        chis.append(c)
    chis = np.array(chis); i = int(np.argmin(chis))
    ok = [grid[j] for j in range(len(grid)) if chis[j] <= chis[i] + 1]
    n_pts = 4 * len(meas)
    # chi2 of the pre-registered g (nearest grid point) for comparison
    gp = PRED[sp] if sp in PRED else PRED[sp[::-1]]
    tr = traj(x0, m, gp, T, ndt)
    cp = sum(float(np.sum((P - tr[int(round(t / ndt))]) ** 2)) / SIG ** 2 for t, P in meas if int(round(t / ndt)) < len(tr))
    print(f"{rid} {sp} n={len(meas)} g_best={grid[i]:.3f} ({min(ok):.3f}..{max(ok):.3f}) chi2/n={chis[i]/n_pts:.2f}"
          f" | pre-reg g={gp:+.2f} chi2/n={cp/n_pts:.2f}", flush=True)
