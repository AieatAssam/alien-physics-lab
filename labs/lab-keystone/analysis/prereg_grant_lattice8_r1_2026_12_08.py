"""Pre-registration (lab-keystone, written 2026-12-08 before tonight's grant results exist).

Design: eight particles at rest on a 4 x 2 lattice, nearest-neighbour spacing 1.0.
  row y = 4.5: x = 4, 5, 6, 7 with species A B C A
  row y = 5.5: x = 4, 5, 6, 7 with species B C A B
  T = 10, tracker only, sample_dt 0.01 (1000 samples).
Permuted variant (grant 002): row y=4.5 C A B C; row y=5.5 A B C A.
Extended variant (grant 003): same as 001 with T = 30, sample_dt 0.015 (2000 samples).

Two pre-registered predictors (both pairwise sums, RK4, internal step 0.001, elastic walls at 0 and 10):
  Model A  (P-0044 table, the 2026-12-07 law): a_i = q_i q_j K(r) / (m_i r^2.5), attractive when q_i q_j > 0,
           q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}, K flat at 17.834 for r < 5 (table end value),
           floor r = 0.5.
  Model B  (close-range r = 1 coefficients, species-ordered): a_i = K_ij / r^2.5 directed toward j, with
           K_AA 11.3 (P-0012), K_AB 5.39 and K_BA 7.33 (P-0020), K_AC -6.25 and K_CA -14.78 (P-0016),
           K_BB 3.92 (mean of P-0017 3.98 and P-0019 3.86), K_BC -4.32 and K_CB -7.31 (P-0015),
           K_CC 9.31 (P-0018). Negative = repulsion. Same floor r = 0.5. Constant K (no r dependence beyond r^-2.5).
  Null    zero force (straight-line motion, all particles at rest), for scale only.

Pass criterion (pre-registered): RMSE/L <= 0.01 over t <= 0.5 for the model.
Model B is the one the close-range constants support; Model A is the 2026-12-07 law applied at r = 1.
Expected: Model A overshoots A-A and A-C coupling at r = 1; Model B should match at t <= 0.5 if the r = 1
pair constants are additive in an 8-body lattice. Both are pre-registered; a fail on both counts against
pairwise additivity at spacing 1.0.
Output: predicted positions at t = 0.25, 0.5, 1.0, 2.0, 3.0, 5.0, 10.0 for each model, and the time of first
pair separation below 0.5 for each model.
Run with: python3 -I prereg_grant_lattice8_r1_2026_12_08.py
"""
import json, math, sys

L = 10.0
H = 0.001
R_FLOOR = 0.5
Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.0, "B": 0.72, "C": 0.42}
K_FLAT = 17.834
KB = {("A", "A"): 11.3, ("A", "B"): 5.39, ("B", "A"): 7.33, ("A", "C"): -6.25, ("C", "A"): -14.78,
      ("B", "B"): 3.92, ("B", "C"): -4.32, ("C", "B"): -7.31, ("C", "C"): 9.31}


def accel_A(x, sp):
    n = len(x); a = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = x[j][0] - x[i][0]; dy = x[j][1] - x[i][1]
            r = math.hypot(dx, dy); rr = max(r, R_FLOOR)
            ux, uy = dx / r, dy / r
            qq = Q[sp[i]] * Q[sp[j]]
            fi = qq * K_FLAT / (M[sp[i]] * rr ** 2.5)
            fj = qq * K_FLAT / (M[sp[j]] * rr ** 2.5)
            a[i][0] += fi * ux; a[i][1] += fi * uy
            a[j][0] -= fj * ux; a[j][1] -= fj * uy
    return a


def accel_B(x, sp):
    n = len(x); a = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            dx = x[j][0] - x[i][0]; dy = x[j][1] - x[i][1]
            r = math.hypot(dx, dy); rr = max(r, R_FLOOR)
            f = KB[(sp[i], sp[j])] / rr ** 2.5
            a[i][0] += f * dx / r; a[i][1] += f * dy / r
    return a


def run(x0, v0, sp, accel, times, h=H):
    x = [list(p) for p in x0]; v = [list(p) for p in v0]
    out = {}
    nsteps = int(round(max(times) / h))
    want = sorted(times)
    k = 0
    for step in range(1, nsteps + 1):
        def f(xx, vv):
            return vv, accel(xx, sp)
        def add(p, q, c):
            return [[p[i][d] + c * q[i][d] for d in range(2)] for i in range(len(p))]
        k1x, k1v = f(x, v)
        k2x, k2v = f(add(x, k1x, h / 2), add(v, k1v, h / 2))
        k3x, k3v = f(add(x, k2x, h / 2), add(v, k2v, h / 2))
        k4x, k4v = f(add(x, k3x, h), add(v, k3v, h))
        x = [[x[i][d] + h / 6 * (k1x[i][d] + 2 * k2x[i][d] + 2 * k3x[i][d] + k4x[i][d]) for d in range(2)] for i in range(len(x))]
        v = [[v[i][d] + h / 6 * (k1v[i][d] + 2 * k2v[i][d] + 2 * k3v[i][d] + k4v[i][d]) for d in range(2)] for i in range(len(v))]
        for i in range(len(x)):
            for d in range(2):
                if x[i][d] < 0: x[i][d] = -x[i][d]; v[i][d] = -v[i][d]
                if x[i][d] > L: x[i][d] = 2 * L - x[i][d]; v[i][d] = -v[i][d]
        t = step * h
        while k < len(want) and want[k] <= t + 1e-9:
            out[round(want[k], 6)] = [list(p) for p in x]
            k += 1
    return out


def layout(variant):
    if variant == "permuted":
        row1 = ["C", "A", "B", "C"]; row2 = ["A", "B", "C", "A"]
    else:
        row1 = ["A", "B", "C", "A"]; row2 = ["B", "C", "A", "B"]
    pos = []; sp = []
    for k, s in enumerate(row1):
        pos.append([4.0 + k, 4.5]); sp.append(s)
    for k, s in enumerate(row2):
        pos.append([4.0 + k, 5.5]); sp.append(s)
    return pos, [[0.0, 0.0] for _ in pos], sp


def first_close(x0, v0, sp, accel, thr, tmax=10.0):
    x = [list(p) for p in x0]; v = [list(p) for p in v0]
    h = H
    for step in range(1, int(tmax / h) + 1):
        def f(xx, vv):
            return vv, accel(xx, sp)
        def add(p, q, c):
            return [[p[i][d] + c * q[i][d] for d in range(2)] for i in range(len(p))]
        k1x, k1v = f(x, v)
        k2x, k2v = f(add(x, k1x, h / 2), add(v, k1v, h / 2))
        k3x, k3v = f(add(x, k2x, h / 2), add(v, k2v, h / 2))
        k4x, k4v = f(add(x, k3x, h), add(v, k3v, h))
        x = [[x[i][d] + h / 6 * (k1x[i][d] + 2 * k2x[i][d] + 2 * k3x[i][d] + k4x[i][d]) for d in range(2)] for i in range(len(x))]
        v = [[v[i][d] + h / 6 * (k1v[i][d] + 2 * k2v[i][d] + 2 * k3v[i][d] + k4v[i][d]) for d in range(2)] for i in range(len(v))]
        for i in range(len(x)):
            for d in range(2):
                if x[i][d] < 0: x[i][d] = -x[i][d]; v[i][d] = -v[i][d]
                if x[i][d] > L: x[i][d] = 2 * L - x[i][d]; v[i][d] = -v[i][d]
        m = min(math.dist(x[i], x[j]) for i in range(len(x)) for j in range(i + 1, len(x)))
        if m < thr:
            return round(step * h, 4)
    return None


def main():
    times = [0.25, 0.5, 1.0, 2.0, 3.0, 5.0, 10.0]
    result = {}
    for variant in ["base", "permuted"]:
        x0, v0, sp = layout(variant)
        pa = run(x0, v0, sp, accel_A, times)
        pb = run(x0, v0, sp, accel_B, times)
        result[variant] = {
            "model_A": {str(t): pa[t] for t in times},
            "model_B": {str(t): pb[t] for t in times},
            "first_sep_below_0.5": {"model_A": first_close(x0, v0, sp, accel_A, 0.5),
                                    "model_B": first_close(x0, v0, sp, accel_B, 0.5)},
        }
    print(json.dumps(result))


if __name__ == "__main__":
    main()
