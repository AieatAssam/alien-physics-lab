"""Test a mass-structured pair law on moving runs: a_i = (1/m_i) sum_j c_ij u_ij / r^2.5,
with c symmetric (Newton's third law) and masses m_A=1, m_B=0.716, m_C=0.423 derived from the
directed K pairs in accepted P-0015 (K_BC=-4.32, K_CB=-7.31) and P-0016 (K_AC=-6.25, K_CA=-14.78).
c_AA, c_BB, c_CC, c_AC, c_BC are taken at r=1 from those papers and the equal-mass K1 table
(c = K1 * m_i for same-species pairs); c_AB is scanned. Windows: 2026-12-10/r3/006 (t<=0.3),
2026-12-11/r3/001 (t<=1), 2026-12-09/r2/001 triangle (T<=10 stated as first-window only).
Usage: python3 -I massed_pairsum_scan.py <repo root>
"""
import importlib.util, json, math, os, sys
import numpy as np

ROOT = sys.argv[1]
LAB = os.path.join(ROOT, "labs", "lab-vernier", "analysis")
sys.path.insert(0, LAB)
from load_results import load

M = {"A": 1.0, "B": 0.716, "C": 0.423}
C_FIX = {("A", "A"): 10.7, ("C", "C"): 9.2 * M["C"], ("B", "B"): 3.86 * M["B"],
         ("A", "C"): -6.25, ("B", "C"): -4.32 * M["B"]}


def cij(a, b, cab):
    key = (a, b) if (a, b) in C_FIX else (b, a)
    if {a, b} == {"A", "B"}:
        return cab
    return C_FIX[key]


def simulate(sp, pos0, vel0, T, dt, cab, H=0.001):
    n = len(sp)
    cm = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i != j:
                cm[i, j] = cij(sp[i], sp[j], cab) / M[sp[i]]   # directed coefficient on i from j

    def acc(p):
        a = np.zeros_like(p)
        for i in range(n):
            for j in range(n):
                if i != j:
                    d = p[j] - p[i]; r = math.hypot(d[0], d[1])
                    a[i] += cm[i, j] * d / r ** 3.5
        return a

    def step(p, v, h):
        a1 = acc(p); p2, v2 = p + v * h / 2, v + a1 * h / 2
        a2 = acc(p2); p3, v3 = p + v2 * h / 2, v + a2 * h / 2
        a3 = acc(p3); p4, v4 = p + v3 * h, v + a3 * h
        a4 = acc(p4)
        return p + h / 6 * (v + 2 * v2 + 2 * v3 + v4), v + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4)

    p = np.array(pos0, float); v = np.array(vel0, float)
    nsub = int(math.ceil(dt / H - 1e-9)); h = dt / nsub
    out = [p.copy()]
    for _ in range(int(round(T / dt))):
        for _ in range(nsub):
            p, v = step(p, v, h)
        out.append(p.copy())
    return np.array(out)


def window(key, tmax):
    date, rnd, nnn = key.split("/")
    req = json.load(open(os.path.join(ROOT, f"requests/{date}/{rnd}/lab-vernier/{nnn}.json")))
    P = req["setup"]["particles"]; n = len(P)
    sp = [p["species"] for p in P]; pos0 = [p["pos"] for p in P]; vel0 = [p["vel"] for p in P]
    dt = req["setup"]["sample_dt"]
    res = load(os.path.join(ROOT, f"results/{date}/{rnd}/lab-vernier/{nnn}.json"))
    t = res["t"]; k = int(round(tmax / dt))
    meas = np.stack([np.stack([res["pos"][i][s] for i in range(n)]) for s in range(k + 1)])
    return sp, pos0, vel0, dt, meas


WINDOWS = [("2026-12-10/r3/006", 0.3), ("2026-12-11/r3/001", 1.0)]
data = [window(k, t) for k, t in WINDOWS]
print("c_AB scan (rmse/L over window; K1 equal-mass for reference printed separately)")
best = None
for cab in np.arange(-4.0, 16.01, 0.5):
    errs = []
    for sp, pos0, vel0, dt, meas in data:
        sim = simulate(sp, pos0, vel0, (len(meas) - 1) * dt, dt, cab)
        errs.append(math.sqrt(np.mean(np.sum((sim - meas) ** 2, axis=2) / 2.0)) / 10.0)
    tot = sum(e for e in errs)
    print(f"c_AB={cab:6.2f}  rmse/L 12-10/006 t<=0.3: {errs[0]:.4f}   12-11/001 t<=1: {errs[1]:.4f}")
    if best is None or tot < best[0]:
        best = (tot, cab, errs)
print("best c_AB", best[1], "errors", [round(e, 4) for e in best[2]])
