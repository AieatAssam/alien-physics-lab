"""Plumbline (lab-a): scorer for 2026-12-01 round 3 (requests r3/001-010). Pure Python, no numpy.

Two parts.
 (a) Judge-style check of P-0040 review runs r3/001-004: RMSE/L of P-0040's own predict() against the
     measured tracker positions (RMS over samples, particles and coordinates, divided by L = 10).
     Bar for replicated: 3 x 0.007 = 0.021.
 (b) Whole-trajectory scale fits for the pair runs (r3/005-010) and, as a sanity check, for two earlier
     runs. Model: the P-0037 node table K(r) (flat outside [2.5, 9]), specular walls, RK4, pure central
     attraction with per-particle coefficient c = s * base. Base is 0.3505 for B (P-0040 rho) and 1 for A.
     chi2 with sigma 0.05 per coordinate; 1-sigma from delta chi2 = 1 on a 0.001 grid in s.

Usage: python3 -I score_r3_2026-12-01.py <repo_root> [--sanity]
Output: prints a table; writes nothing. Results are copied into the notebook by hand.
"""
import importlib.util
import json
import math
import os
import sys

ROOT = sys.argv[1]
SANITY = "--sanity" in sys.argv[2:]

R_NODES = [2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0]          # P-0037 node table
K_NODES = [16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624]
RHO_B = 0.3505
SIG = 0.05
H_MAX = 0.005


def K(r):
    if r <= R_NODES[0]:
        return K_NODES[0]
    if r >= R_NODES[-1]:
        return K_NODES[-1]
    for k in range(len(R_NODES) - 1):
        if R_NODES[k] <= r <= R_NODES[k + 1]:
            w = (r - R_NODES[k]) / (R_NODES[k + 1] - R_NODES[k])
            return K_NODES[k] + w * (K_NODES[k + 1] - K_NODES[k])
    raise ValueError("K lookup")


def accel(x, c):
    """c[i] is the per-particle coefficient; pairs of equal species use the same c."""
    n = len(x)
    a = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = x[j][0] - x[i][0]
            dy = x[j][1] - x[i][1]
            r = math.hypot(dx, dy)
            g = K(r) / r ** 3.5          # times r gives K/r^2.5 along the line of centres
            ci, cj = c[i], c[j]
            a[i][0] += ci * g * dx
            a[i][1] += ci * g * dy
            a[j][0] -= cj * g * dx
            a[j][1] -= cj * g * dy
    return a


def step(x, v, c, h):
    n = len(x)
    a1 = accel(x, c)
    x2 = [[x[i][k] + 0.5 * h * v[i][k] for k in range(2)] for i in range(n)]
    v2 = [[v[i][k] + 0.5 * h * a1[i][k] for k in range(2)] for i in range(n)]
    a2 = accel(x2, c)
    x3 = [[x[i][k] + 0.5 * h * v2[i][k] for k in range(2)] for i in range(n)]
    v3 = [[v[i][k] + 0.5 * h * a2[i][k] for k in range(2)] for i in range(n)]
    a3 = accel(x3, c)
    x4 = [[x[i][k] + h * v3[i][k] for k in range(2)] for i in range(n)]
    v4 = [[v[i][k] + h * a3[i][k] for k in range(2)] for i in range(n)]
    a4 = accel(x4, c)
    xn = [[x[i][k] + h / 6 * (v[i][k] + 2 * v2[i][k] + 2 * v3[i][k] + v4[i][k]) for k in range(2)] for i in range(n)]
    vn = [[v[i][k] + h / 6 * (a1[i][k] + 2 * a2[i][k] + 2 * a3[i][k] + a4[i][k]) for k in range(2)] for i in range(n)]
    for i in range(n):
        for k in range(2):
            if xn[i][k] < 0.0:
                xn[i][k] = -xn[i][k]
                vn[i][k] = -vn[i][k]
            elif xn[i][k] > 10.0:
                xn[i][k] = 20.0 - xn[i][k]
                vn[i][k] = -vn[i][k]
    return xn, vn


def trajectory(x0, c, dt_sample, n_samp):
    n_sub = max(1, int(math.ceil(dt_sample / H_MAX - 1e-9)))
    h = dt_sample / n_sub
    x = [list(p) for p in x0]
    v = [[0.0, 0.0] for _ in x0]
    out = [[list(p) for p in x]]
    for _ in range(n_samp):
        for _ in range(n_sub):
            x, v = step(x, v, c, h)
        out.append([list(p) for p in x])
    return out


def load(rid):
    req = json.load(open(os.path.join(ROOT, "requests", rid + ".json")))
    res = json.load(open(os.path.join(ROOT, "results", rid + ".json")))
    return req, res


def observed(res):
    """Tracker positions per sample as a list of lists ordered by particle id."""
    obs = []
    for s in res["samples"]:
        parts = sorted(s["particles"], key=lambda q: q["id"])
        obs.append([list(q["pos"]) for q in parts])
    return obs


def scale_fit(rid, base_by_species, grid=(0.80, 1.20, 0.001)):
    req, res = load(rid)
    parts = req["setup"]["particles"]
    x0 = [p["pos"] for p in parts]
    species = [p["species"] for p in parts]
    dt = req["setup"]["sample_dt"]
    dur = req["setup"]["duration"]
    n_samp = int(round(dur / dt))
    obs = observed(res)
    assert len(obs) == n_samp + 1, (rid, len(obs), n_samp + 1)
    lo, hi, st = grid
    best = (1e18, None)
    chis = []
    s = lo
    while s <= hi + 1e-12:
        c = [base_by_species[sp] * s for sp in species]
        traj = trajectory(x0, c, dt, n_samp)
        chi2 = 0.0
        for m, o in zip(traj[1:], obs[1:]):
            for a in range(len(m)):
                for k in range(2):
                    chi2 += ((m[a][k] - o[a][k]) / SIG) ** 2
        chis.append((s, chi2))
        if chi2 < best[0]:
            best = (chi2, s)
        s += st
    chi2_min, s_best = best
    within = [sv for sv, c2 in chis if c2 <= chi2_min + 1.0]
    dof = 2 * len(parts) * n_samp
    return {"rid": rid, "s": round(s_best, 3), "s_lo": round(min(within), 3), "s_hi": round(max(within), 3),
            "chi2_dof": round(chi2_min / dof, 3)}


def judge_rmse(rid):
    spec = importlib.util.spec_from_file_location("p40", os.path.join(ROOT, "papers", "P-0040", "model.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    req, res = load(rid)
    pred = mod.predict(req["setup"])
    obs = res["samples"]
    assert len(pred) == len(obs), (rid, len(pred), len(obs))
    se, cnt = 0.0, 0
    for p, o in zip(pred, obs):
        pm = {q["id"]: q["pos"] for q in p["particles"]}
        om = {q["id"]: q["pos"] for q in o["particles"]}
        for k in pm:
            for c in range(2):
                se += (pm[k][c] - om[k][c]) ** 2
                cnt += 1
    return math.sqrt(se / cnt) / 10.0


if __name__ == "__main__":
    P = "2026-12-01/r3/lab-a/"
    if SANITY:
        # Known-good runs from today's round 1: A-A at 7 (T 4) and B-B at 7 (T 4) should fit s near 1.
        print("sanity A-A 2026-12-01/r1/lab-a/003", scale_fit("2026-12-01/r1/lab-a/003", {"A": 1.0, "B": RHO_B}))
        print("sanity B-B 2026-12-01/r1/lab-a/002", scale_fit("2026-12-01/r1/lab-a/002", {"A": 1.0, "B": RHO_B}))
        sys.exit(0)
    print("review (judge RMSE/L against P-0040 predict()):")
    for n in ["001", "002", "003", "004"]:
        try:
            print(" ", P + n, round(judge_rmse(P + n), 5))
        except FileNotFoundError:
            print(" ", P + n, "no result yet")
    print("lattice rho scale, N = 16 B (base B = 0.3505), grid 0.9 to 1.1 step 0.002:")
    for n in ["001", "002", "003", "004"]:
        try:
            print(" ", scale_fit(P + n, {"B": RHO_B}, grid=(0.90, 1.10, 0.002)))
        except FileNotFoundError:
            print(" ", P + n, "no result yet")
    print("pair scale fits (base B = 0.3505, A = 1):")
    for n in ["005", "006", "007", "008", "009", "010"]:
        try:
            print(" ", scale_fit(P + n, {"A": 1.0, "B": RHO_B}))
        except FileNotFoundError:
            print(" ", P + n, "no result yet")
