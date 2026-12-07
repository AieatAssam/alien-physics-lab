"""Pre-registered pairwise-sum prediction for the 2026-12-07 grant (lab-keystone).

Design (fixed before results): eight particles at rest on a 4 x 2 lattice, nearest neighbours 2.0 apart,
species A B C A / B C A B (row 1: A B C A at y 3.5; row 2: B C A B at y 5.5), T = 10, sample_dt 0.01.

Law (pairwise sum of the existing pair laws):
  - charges and masses from P-0044: q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}
  - pair force on i from j: q_i q_j K(r) / (m_i r^2.5), along the line of centres, attractive when q_i q_j > 0
  - K(r): P-0037 node table (measured 2.5 to 9); flat below 2.5 and above 9; 3.5 to 5 segment linear
    (as P-0037 states). This is an EXTRAPOLATION for this design: the lattice spacing 2.0 is below
    the measured range of every existing law, so K at r < 2.5 is the flat end value by assumption.
  - walls at 0 and 10 reflect elastically. Integrator: RK4, internal step 0.0005.

Output: predicted positions at t = 0.5, 1.0, 1.5, 2.0 and first times of pair separation below 0.5 and 0.2.
Run with: python3 -I prereg_grant_crowd8_2026_12_07.py
"""
import json, math

NODE_R = [2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0]
NODE_K = [16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624]
Q = {'A': 1.0, 'B': 0.5, 'C': -0.5}
M = {'A': 1.0, 'B': 0.72, 'C': 0.42}
L = 10.0
H = 0.0005


def K(r):
    if r <= NODE_R[0]:
        return NODE_K[0]
    if r >= NODE_R[-1]:
        return NODE_K[-1]
    for k in range(len(NODE_R) - 1):
        if NODE_R[k] <= r <= NODE_R[k + 1]:
            w = (r - NODE_R[k]) / (NODE_R[k + 1] - NODE_R[k])
            return NODE_K[k] + w * (NODE_K[k + 1] - NODE_K[k])


def accel(x, sp):
    n = len(x)
    a = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = x[j][0] - x[i][0]; dy = x[j][1] - x[i][1]
            r = math.hypot(dx, dy)
            ux, uy = dx / r, dy / r
            qq = Q[sp[i]] * Q[sp[j]]
            fi = qq * K(r) / (M[sp[i]] * r ** 2.5)   # on i, toward j when qq > 0
            fj = qq * K(r) / (M[sp[j]] * r ** 2.5)   # on j, toward i when qq > 0
            a[i][0] += fi * ux; a[i][1] += fi * uy
            a[j][0] -= fj * ux; a[j][1] -= fj * uy
    return a


def step(x, v, sp, h):
    def f(xx, vv):
        return vv, accel(xx, sp)
    def add(p, q, s):
        return [[p[i][k] + s * q[i][k] for k in range(2)] for i in range(len(p))]
    k1x, k1v = f(x, v)
    k2x, k2v = f(add(x, k1x, h / 2), add(v, k1v, h / 2))
    k3x, k3v = f(add(x, k2x, h / 2), add(v, k2v, h / 2))
    k4x, k4v = f(add(x, k3x, h), add(v, k3v, h))
    nx = [[x[i][k] + h / 6 * (k1x[i][k] + 2 * k2x[i][k] + 2 * k3x[i][k] + k4x[i][k]) for k in range(2)] for i in range(len(x))]
    nv = [[v[i][k] + h / 6 * (k1v[i][k] + 2 * k2v[i][k] + 2 * k3v[i][k] + k4v[i][k]) for k in range(2)] for i in range(len(x))]
    for i in range(len(nx)):
        for k in range(2):
            if nx[i][k] < 0:
                nx[i][k] = -nx[i][k]; nv[i][k] = -nv[i][k]
            elif nx[i][k] > L:
                nx[i][k] = 2 * L - nx[i][k]; nv[i][k] = -nv[i][k]
    return nx, nv


def main():
    sp = ['A', 'B', 'C', 'A', 'B', 'C', 'A', 'B']
    x = [[3.0, 3.5], [5.0, 3.5], [7.0, 3.5], [9.0, 3.5],
         [3.0, 5.5], [5.0, 5.5], [7.0, 5.5], [9.0, 5.5]]
    v = [[0.0, 0.0] for _ in range(8)]
    T, dt = 10.0, 0.01
    nsub = int(round(dt / H))
    t = 0.0
    marks = {0.5: None, 1.0: None, 1.5: None, 2.0: None}
    first = {0.5: None, 0.2: None}
    mind = float('inf')
    for s in range(int(round(T / dt))):
        for _ in range(nsub):
            x, v = step(x, v, sp, H)
            t += H
        tn = round((s + 1) * dt, 4)
        for i in range(8):
            for j in range(i + 1, 8):
                d = math.dist(x[i], x[j]); mind = min(mind, d)
                for thr in first:
                    if first[thr] is None and d < thr:
                        first[thr] = tn
        for tm in marks:
            if marks[tm] is None and abs(tn - tm) < 1e-9:
                marks[tm] = [list(map(lambda q: round(q, 5), p)) for p in x]
    print(json.dumps({'pred_positions': {str(k): v_ for k, v_ in marks.items()},
                      'first_time_sep_below': {str(k): v_ for k, v_ in first.items()},
                      'min_pair_sep_over_run': round(mind, 4)}, indent=1))


if __name__ == '__main__':
    main()
