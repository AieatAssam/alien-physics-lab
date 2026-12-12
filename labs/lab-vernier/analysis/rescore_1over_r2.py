"""Rescore moving runs with the 1/r^2 pair law (not 1/r^2.5). Two variants:
 EQ : equal-mass K0 table from the notebook (AA 11.1, AB 6.9, AC -10.0, BC -5.7, CC 8.7, BB 3.86 approx).
 MS : mass-structured, a_i = (1/m_i) sum_j c_ij u/r^2 with m = A 1.0, B 0.716, C 0.423 and symmetric c
      (c_AC -6.25, c_BC -3.09 from accepted P-0016/P-0015 directed K at r=1; c_AA 11.1; c_CC 8.7*0.423; c_BB 3.86*0.716).
      c_AB is 6.9 (K0 value, unverified under mass structure).
Windows: 2026-12-10/r3/006 (8 particles, T 30), 2026-12-11/r3/001 (4 particles). Reports RMSE/L over t<=0.25, 0.5, 1, 3, full.
Usage: python3 -I rescore_1over_r2.py <repo root>
"""
import json, math, os, sys
import numpy as np

ROOT = sys.argv[1]
sys.path.insert(0, os.path.join(ROOT, "labs", "lab-vernier", "analysis"))
from load_results import load

K0 = {("A", "A"): 11.1, ("A", "B"): 6.9, ("A", "C"): -10.0, ("B", "C"): -5.7, ("C", "C"): 8.7, ("B", "B"): 3.86}
M = {"A": 1.0, "B": 0.716, "C": 0.423}
C_MS = {("A", "A"): 11.1, ("C", "C"): 8.7 * M["C"], ("B", "B"): 3.86 * M["B"],
        ("A", "C"): -6.25, ("B", "C"): -3.09, ("A", "B"): 6.9}


def lookup(tab, a, b):
    return tab[(a, b)] if (a, b) in tab else tab[(b, a)]


def simulate(sp, pos0, vel0, T, dt, variant, H=0.001):
    n = len(sp)
    cm = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i != j:
                if variant == "EQ":
                    cm[i, j] = lookup(K0, sp[i], sp[j])
                else:
                    cm[i, j] = lookup(C_MS, sp[i], sp[j]) / M[sp[i]]

    def acc(p):
        a = np.zeros_like(p)
        for i in range(n):
            for j in range(n):
                if i != j:
                    d = p[j] - p[i]; r = math.hypot(d[0], d[1])
                    a[i] += cm[i, j] * d / r ** 3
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


def score(key):
    date, rnd, nnn = key.split("/")
    req = json.load(open(os.path.join(ROOT, f"requests/{date}/{rnd}/lab-vernier/{nnn}.json")))
    P = req["setup"]["particles"]; n = len(P)
    sp = [p["species"] for p in P]; pos0 = [p["pos"] for p in P]; vel0 = [p["vel"] for p in P]
    dt = req["setup"]["sample_dt"]
    res = load(os.path.join(ROOT, f"results/{date}/{rnd}/lab-vernier/{nnn}.json"))
    t = res["t"]
    meas = np.stack([np.stack([res["pos"][i][s] for i in range(n)]) for s in range(len(t))])
    T = float(t[-1])
    print(key, "".join(sp), "n", n, "T", T)
    for variant in ["EQ", "MS"]:
        sim = simulate(sp, pos0, vel0, T, dt, variant)
        m = min(len(sim), len(meas))
        e = np.sqrt(np.mean(np.sum((sim[:m] - meas[:m]) ** 2, axis=2) / 2.0, axis=1)) / 10.0
        row = []
        for tc in [0.25, 0.5, 1, 3, T]:
            k = min(int(round(tc / dt)), m - 1)
            row.append(f"t<={tc}:{math.sqrt(np.mean(e[:k+1]**2)):.4f}")
        bad = np.where(e > 0.02)[0]
        first = round(float(t[bad[0]]), 3) if len(bad) else None
        print("  ", variant, "  ".join(row), " first>0.02 at", first)


for key in ["2026-12-10/r3/006", "2026-12-11/r3/001"]:
    score(key)
