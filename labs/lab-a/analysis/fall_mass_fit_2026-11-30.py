"""Plumbline: refit the 2026-11-26 species falls (r1/013-019, pre-contact window) with a MASS-weighted two-body model.
Two-body, equal and opposite force F = s * K(r) / r^2.5 along the line (K = A-A table, s = coupling scale), a_i = F / m_i,
masses m_A = 1, m_B = 0.72, m_C = 0.42 (fixed from r2/001-004 momentum check, see notebook). Free: s per run.
Compare to the symmetric (equal-response, m = 1) fit that gave chi2/dof 2.4 (AB) and 233 (AC).
Run: python3 -I fall_mass_fit_2026-11-30.py <repo_root> <site-packages dir> [P29|P37]
"""
import json, math, os, sys
ROOT = sys.argv[1]
sys.path.insert(0, sys.argv[2])
import numpy as np  # noqa: E402
KT = sys.argv[3] if len(sys.argv) > 3 else "P37"
R_T = {"P37": (np.array([2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0]),
               np.array([16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624])),
       "P29": (np.array([5.0, 6.0, 7.0, 8.0, 9.0]), np.array([17.834, 16.617, 15.121, 13.432, 11.624]))}[KT]
def K(r):
    return float(np.interp(r, *R_T))
M = {"A": 1.0, "B": 0.72, "C": 0.42}
def sim(x0, v0, m, s, T, dt):
    x = np.array(x0, float); v = np.array(v0, float)
    def acc(x):
        d = x[1] - x[0]; r = math.hypot(*d)
        F = s * K(r) / r ** 2.5 * d / r
        return np.array([F / m[0], -F / m[1]])
    out = {0.0: x.copy()}; t = 0.0; n = int(round(T / dt))
    for _ in range(n):
        h = dt
        k1x, k1v = v, acc(x)
        x2, v2 = x + h/2*k1x, v + h/2*k1v; k2x, k2v = v2, acc(x2)
        x3, v3 = x + h/2*k2x, v + h/2*k2v; k3x, k3v = v3, acc(x3)
        x4, v4 = x + h*k3x, v + h*k3v; k4x, k4v = v4, acc(x4)
        x = x + h/6*(k1x+2*k2x+2*k3x+k4x); v = v + h/6*(k1v+2*k2v+2*k3v+k4v); t += h
        t = round(t, 10); out[t] = x.copy()
    return out
def load(tag, num, sp_res):
    req = json.load(open(os.path.join(ROOT, f"requests/{sp_res}/{num}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/{sp_res}/{num}.json")))
    return req, res
def fit(sp_key, reqpath, respath, m_map, label):
    req = json.load(open(os.path.join(ROOT, reqpath)))
    res = json.load(open(os.path.join(ROOT, respath)))
    sp = [p["species"] for p in req["setup"]["particles"]]
    x0 = [p["pos"] for p in req["setup"]["particles"]]
    T = req["setup"]["duration"]
    m = [m_map[sp[0]], m_map[sp[1]]]
    meas = []
    for smp in res["samples"]:
        P = np.array([p["pos"] for p in sorted(smp["particles"], key=lambda q: q["id"])])
        sep = math.dist(P[0], P[1])
        if sep > 2.5 and smp["t"] > 0:   # pre-contact window (judge rule used before)
            meas.append((smp["t"], P))
    best = None; grid = np.linspace(-1.2, 1.6, 281)
    rows = []
    for s in grid:
        traj = sim(x0, [[0, 0], [0, 0]], m, s, T, 0.002)
        chi2 = 0.0; n = 0
        for t, P in meas:
            key = round(t, 10)
            Q = traj.get(key)
            if Q is None: continue
            chi2 += float(np.sum((P - Q) ** 2)) / 0.05 ** 2; n += 4
        rows.append((chi2 / max(n, 1), s))
    c2, s_best = min(rows)
    dof = max(sum(4 for _ in meas) - 1, 1)
    print(f"{label} {''.join(sp)} T={T} n_pre={len(meas)} best s={s_best:.3f} chi2/dof={c2:.2f} (K table {KT}, masses {m})")
    return s_best, c2
if __name__ == "__main__":
    fit("", "requests/2026-11-26/r1/lab-a/013.json", "results/2026-11-26/r1/lab-a/013.json", M, "AB horiz")
    fit("", "requests/2026-11-26/r1/lab-a/014.json", "results/2026-11-26/r1/lab-a/014.json", M, "AB diag ")
    fit("", "requests/2026-11-26/r1/lab-a/019.json", "results/2026-11-26/r1/lab-a/019.json", M, "AC horiz")
    fit("", "requests/2026-11-26/r1/lab-a/019.json", "results/2026-11-26/r1/lab-a/019.json", {"A":1.0,"B":1.0,"C":1.0}, "AC sym (m=1)")
