"""Plumbline scoring of the 2026-11-27 species runs, mass-aware pair law (2026-11-29).

Corrects labs/lab-a/analysis/fit_mass_scale_2026-11-27.py in three ways:
  1. the coupling grid includes negative g (repulsive pairs: A-C, B-C);
  2. chi2 is normalised by the true number of residual components (4 per sample, 2 particles x 2 coords);
  3. only samples before the first measured separation below 2.5 enter the fit (notebook judge rule).

Model (two bodies, no walls reached): a_0 = +F/m0 u, a_1 = -F/m1 u, F = g K(r)/r^2.5,
K(r) = P-0029 table (piecewise linear on 5..9, clamped outside). Masses m_A = 1, m_B = 0.72, m_C = 0.42.
Also reports the model-free momentum ratio over late windows, R = -sum(dA.dX)/sum(dX.dX).
Run: python3 -I score_mass_2026-11-29.py <repo_root> <site-packages dir for numpy>
"""
import json
import math
import os
import sys

sys.path.insert(0, sys.argv[2])
import numpy as np  # noqa: E402

ROOT = sys.argv[1]
SIG = 0.05
MASS = {"A": 1.0, "B": 0.72, "C": 0.42}
R_TAB = np.array([5.0, 6.0, 7.0, 8.0, 9.0])
K_TAB = np.array([17.834, 16.617, 15.121, 13.432, 11.624])
H = 0.005
GRID = np.round(np.arange(-1.2, 1.4001, 0.02), 4)


def K(r):
    return float(np.interp(r, R_TAB, K_TAB))


def simulate(x0, sp, g, T, dt_out):
    m0, m1 = MASS[sp[0]], MASS[sp[1]]
    x = np.array(x0, dtype=float)
    v = np.zeros((2, 2))

    def acc(x):
        d = x[1] - x[0]
        r = math.hypot(d[0], d[1])
        f = g * K(r) / r ** 2.5
        u = d / r
        return np.array([f * u / m0, -f * u / m1])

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
            t += h
        out.append(x.copy())
    return out


def load(rd, n):
    req = json.load(open(os.path.join(ROOT, "requests", rd, n + ".json")))
    res = json.load(open(os.path.join(ROOT, "results", rd, n + ".json")))
    return req, res


def pre_contact_cut(res):
    """Index of first sample whose measured separation is below 2.5 (exclusive end)."""
    for k, smp in enumerate(res["samples"]):
        p = smp["particles"]
        if math.dist(p[0]["pos"], p[1]["pos"]) < 2.5:
            return k
    return len(res["samples"])


def fit_g(req, res):
    s = req["setup"]
    sp = [p["species"] for p in s["particles"]]
    x0 = [p["pos"] for p in s["particles"]]
    cut = pre_contact_cut(res)
    meas = [np.array([smp["particles"][i]["pos"] for i in range(2)]) for smp in res["samples"]]
    chis = []
    for g in GRID:
        pr = simulate(x0, sp, g, s["duration"], s["sample_dt"])
        c = 0.0
        for k in range(1, cut):
            c += float(np.sum((meas[k] - pr[k]) ** 2)) / SIG ** 2
        chis.append(c)
    chis = np.array(chis)
    i = int(np.argmin(chis))
    ok = GRID[chis <= chis[i] + 1.0]
    ncomp = 4 * (cut - 1)
    return sp, cut, GRID[i], ok.min(), ok.max(), chis[i] / ncomp


def momentum_ratio(res, t_lo, t_hi, sp):
    """Model-free: R = |dA|/|dX| from anti-parallel displacements in the window [t_lo, t_hi]."""
    x0 = np.array([p["pos"] for p in res["samples"][0]["particles"]])
    num = den = 0.0
    for smp in res["samples"]:
        if not (t_lo - 1e-9 <= smp["t"] <= t_hi + 1e-9):
            continue
        x = np.array([p["pos"] for p in smp["particles"]])
        d = x - x0
        num += -float(np.dot(d[0], d[1]))
        den += float(np.dot(d[1], d[1]))
    return num / den if den > 0 else float("nan")


if __name__ == "__main__":
    runs = [
        ("2026-11-27/r1/lab-a", "009"), ("2026-11-27/r1/lab-a", "010"),
        ("2026-11-27/r1/lab-a", "011"), ("2026-11-27/r1/lab-a", "012"),
        ("2026-11-27/r1/lab-a", "013"),
        ("2026-11-26/r2/lab-a", "001"), ("2026-11-26/r2/lab-a", "002"),
        ("2026-11-26/r2/lab-a", "003"), ("2026-11-26/r2/lab-a", "004"),
        ("2026-11-27/r2/lab-a", "001"), ("2026-11-27/r2/lab-a", "002"),
        ("2026-11-27/r2/lab-a", "003"),
    ]
    rs = [("2026-11-27/r3/lab-a", "%03d" % n) for n in range(1, 25)]
    which = sys.argv[3] if len(sys.argv) > 3 else "all"
    if which == "r1r2":
        pass
    elif which == "r3":
        runs = rs
    else:
        runs = runs + rs
    for rd, n in runs:
        req, res = load(rd, n)
        if res.get("status") != "ok" or "samples" not in res:
            print("%s/%s rejected (%s); skipped" % (rd, n, res.get("status")))
            continue
        nparts = len(req["setup"]["particles"])
        label = "".join(p["species"] for p in req["setup"]["particles"])
        T = req["setup"]["duration"]
        if nparts != 2:
            print("%s/%s %s N=%d T=%.2f  (not a 2-body run; see momentum check)" % (rd, n, label, nparts, T))
            continue
        sp, cut, best, lo, hi, rchi = fit_g(req, res)
        r_late = momentum_ratio(res, max(0.8 * T, 0.0), T, sp)
        r0 = math.dist(req["setup"]["particles"][0]["pos"], req["setup"]["particles"][1]["pos"])
        print("%s/%s %s r0=%.2f T=%.2f cut_idx=%d/%d  g=%.3f (%.3f..%.3f)  chi2/dof=%.2f  R_late=%.3f" % (
            rd, n, label, r0, T, cut, len(res["samples"]), best, lo, hi, rchi, r_late))
