"""Plumbline: mass-weighted two-body scale g for every two-particle run in the scored set (2026-11-26 to 2026-11-29).
Model: F = g * K(r) / r^2.5 along the line of centres (equal and opposite); a_i = F / m_i; m = {A 1, B 0.72, C 0.42}.
K = P-0037 nodes (lab-keystone) on [2.5, 9] (includes my measured A-A values at 3.5 to 4.5 within 0.5 per cent).
Fit: g on a grid in [-1.2, 1.6], chi2 over samples with separation > WIN (pre-contact window), sigma 0.05, 1-sigma from delta chi2 = 1.
Run: python3 -I mass_scale_scan_2026-11-30.py <repo_root> <site-packages dir> [WIN]
"""
import json, math, os, sys
ROOT = sys.argv[1]
sys.path.insert(0, sys.argv[2])
WIN = float(sys.argv[3]) if len(sys.argv) > 3 else 3.0
import numpy as np  # noqa: E402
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
RUNS = [
    ("2026-11-27/r1/lab-a", ["009", "010"]), ("2026-11-27/r1/lab-a", ["011", "012"]),
    ("2026-11-27/r2/lab-a", ["001", "002", "003"]),
    ("2026-11-27/r3/lab-a", ["001", "002", "006", "007", "008", "009", "010", "011", "012", "013", "014", "020"]),
    ("2026-11-29/r3/lab-a", ["003", "004"]),
]
for rd, nums in RUNS:
    for n in nums:
        req = json.load(open(os.path.join(ROOT, "requests", rd, n + ".json")))
        res = json.load(open(os.path.join(ROOT, "results", rd, n + ".json")))
        if res.get("status") != "ok" or len(req["setup"]["particles"]) != 2:
            continue
        sp = [p["species"] for p in req["setup"]["particles"]]
        x0 = [p["pos"] for p in req["setup"]["particles"]]
        T, dt = req["setup"]["duration"], req["setup"]["sample_dt"]
        m = [MASS[sp[0]], MASS[sp[1]]]
        meas = []
        for s in res["samples"]:
            P = np.array([p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])])
            if s["t"] > 0 and math.dist(P[0], P[1]) > WIN:
                meas.append((s["t"], P))
        if len(meas) < 5:
            print(f"{rd}/{n} {''.join(sp)}: window too short ({len(meas)})"); continue
        ndt = min(dt, 0.005)
        grid = np.linspace(-1.2, 1.6, 57)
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
        print(f"{rd}/{n} {''.join(sp)} T={T} n={len(meas)} g={grid[i]:.3f} ({min(ok):.3f}..{max(ok):.3f}) chi2/n={chis[i]/n_pts:.2f}", flush=True)
