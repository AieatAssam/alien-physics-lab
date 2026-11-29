"""Plumbline N-body check of the charge-mass pair model on 2026-11-27/r3/lab-a/015-019 (2026-11-29).

Model (candidate, pairwise, Newton III):
  F_ij = g_ij * K(r_ij) / r_ij^2.5 along the line joining i and j, attractive for g_ij > 0,
  a_i = sum_j F_ij / m_i,  g_ij = q_i q_j,  q = {A: 1, B: 0.5, C: -0.5},  m = {A: 1, B: 0.72, C: 0.42}.
  K(r): P-0029 table on [5, 9], clamped outside (np.interp). Elastic walls at 0 and 10.
Judged-style RMSE/L: sqrt(mean over samples, particles, coords of (pred - meas)^2) / 10.
Momentum check (model-free): sum_i m_i (x_i(t) - x_i(0)) should be ~0 up to noise.
Run: python3 -I nbody_charge_2026-11-29.py <repo_root> <site-packages dir>
"""
import json
import math
import os
import sys

sys.path.insert(0, sys.argv[2])
import numpy as np  # noqa: E402

ROOT = sys.argv[1]
L = 10.0
Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.0, "B": 0.72, "C": 0.42}
TABLES = {
    # P-0029 (Plumbline) table, flat below 5 (clamped)
    "P29": (np.array([5.0, 6.0, 7.0, 8.0, 9.0]), np.array([17.834, 16.617, 15.121, 13.432, 11.624])),
    # P-0037 (lab-keystone) nodes, including 2.5, 3.0, 3.5
    "P37": (np.array([2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0]),
            np.array([16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624])),
}
R_TAB, K_TAB = TABLES[os.environ.get("KTAB", "P29")]
H = 0.002


def K(r):
    return float(np.interp(r, R_TAB, K_TAB))


def run_model(x0, species, T, dt_out, qscale=1.0):
    n = len(species)
    q = np.array([Q[s] for s in species]) * qscale
    m = np.array([M[s] for s in species])
    x = np.array(x0, dtype=float)
    v = np.zeros_like(x)

    def acc(x):
        a = np.zeros_like(x)
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                d = x[j] - x[i]
                r = math.hypot(d[0], d[1])
                f = q[i] * q[j] * K(r) / r ** 2.5
                a[i] += f * d / r / m[i]
        return a

    def walls(x, v):
        for k in range(2):
            lo = x[:, k] < 0
            hi = x[:, k] > L
            x[lo, k] = -x[lo, k]
            v[lo, k] = -v[lo, k]
            x[hi, k] = 2 * L - x[hi, k]
            v[hi, k] = -v[hi, k]
        return x, v

    n_out = int(round(T / dt_out))
    out = [x.copy()]
    t = 0.0
    for i in range(1, n_out + 1):
        target = i * dt_out
        while t < target - 1e-12:
            h = min(H, target - t)
            k1x, k1v = v, acc(x)
            x2, v2 = x + h / 2 * k1x, v + h / 2 * k1v
            k2x, k2v = v2, acc(x2)
            x3, v3 = x + h / 2 * k2x, v + h / 2 * k2v
            k3x, k3v = v3, acc(x3)
            x4, v4 = x + h * k3x, v + h * k3v
            k4x, k4v = v4, acc(x4)
            x = x + h / 6 * (k1x + 2 * k2x + 2 * k3x + k4x)
            v = v + h / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
            x, v = walls(x, v)
            t += h
        out.append(x.copy())
    return out


def main():
    rd = "2026-11-27/r3/lab-a"
    for num in ["015", "016", "017", "018", "019"]:
        req = json.load(open(os.path.join(ROOT, "requests", rd, num + ".json")))
        res = json.load(open(os.path.join(ROOT, "results", rd, num + ".json")))
        s = req["setup"]
        species = [p["species"] for p in s["particles"]]
        x0 = [p["pos"] for p in s["particles"]]
        T, dt = s["duration"], s["sample_dt"]
        pred = run_model(x0, species, T, dt)
        se, cnt = 0.0, 0
        mom = []
        for k, smp in enumerate(res["samples"]):
            meas = np.array([p["pos"] for p in smp["particles"]])
            se += float(np.sum((meas - pred[k]) ** 2))
            cnt += meas.size
            if k > 0:
                w = np.array([M[sp] for sp in species])
                dx = meas - np.array(x0)
                mom.append(np.linalg.norm((w[:, None] * dx).sum(axis=0)))
        rmse_l = math.sqrt(se / cnt) / L
        mom_arr = np.array(mom)
        print("%s %s N=%d T=%.1f  RMSE/L=%.5f  momentum |sum m dx| median=%.3f max=%.3f  samples=%d" % (
            num, "".join(species), len(species), T, rmse_l, np.median(mom_arr), mom_arr.max(), len(res["samples"])))



if __name__ == "__main__":
    main()
