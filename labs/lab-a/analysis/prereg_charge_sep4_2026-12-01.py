"""Plumbline (lab-a): pre-registered predictions for the separation-4 charge-mass check (round 1, 2026-12-01).

Law (from 2026-11-30 r1 fits at separation 7): F = g K(r)/r^2.5 along the line of centres, equal and opposite,
a_i = F/m_i, m = {A 1, B 0.72, C 0.42}, K = P-0037 nodes (linear interpolation, flat outside the nodes).
g = pre-registered charge products: AB +0.50, AC -0.50, BC -0.25, BB +0.25, AA +1.00, CC +0.28.
Null alternative used for discrimination: equal masses (m = 1 for all species), same g.
Predicted displacement of each particle at T = 2 (from rest) is printed for both laws.
Pure Python RK4, step 0.001. Usage: python3 -I prereg_charge_sep4_2026-12-01.py
"""
import json
import math

R_T = [2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0]
K_T = [16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624]
G = {"AB": 0.50, "AC": -0.50, "BC": -0.25, "BB": 0.25, "AA": 1.00, "CC": 0.28}
MASS_CHARGED = {"A": 1.0, "B": 0.72, "C": 0.42}
MASS_EQUAL = {"A": 1.0, "B": 1.0, "C": 1.0}
T = 1.5
H = 0.001
CENTRE = (5.0, 5.0)


def K(r):
    if r <= R_T[0]:
        return K_T[0]
    if r >= R_T[-1]:
        return K_T[-1]
    for i in range(len(R_T) - 1):
        if R_T[i] <= r <= R_T[i + 1]:
            f = (r - R_T[i]) / (R_T[i + 1] - R_T[i])
            return K_T[i] + f * (K_T[i + 1] - K_T[i])
    raise ValueError(r)


def run(species, p0, p1, mass, g):
    x = [list(p0), list(p1)]
    v = [[0.0, 0.0], [0.0, 0.0]]
    m = [mass[species[0]], mass[species[1]]]

    def acc(x):
        d = [x[1][0] - x[0][0], x[1][1] - x[0][1]]
        r = math.hypot(*d)
        F = g * K(r) / r ** 2.5
        ax = [F * d[0] / r, F * d[1] / r]
        return [[ax[0] / m[0], ax[1] / m[0]], [-ax[0] / m[1], -ax[1] / m[1]]]

    n = int(round(T / H))
    for _ in range(n):
        a1 = acc(x)
        xm = [[x[i][k] + 0.5 * H * v[i][k] for k in range(2)] for i in range(2)]
        vm = [[v[i][k] + 0.5 * H * a1[i][k] for k in range(2)] for i in range(2)]
        a2 = acc(xm)
        xm2 = [[x[i][k] + 0.5 * H * vm[i][k] for k in range(2)] for i in range(2)]
        vm2 = [[v[i][k] + 0.5 * H * a2[i][k] for k in range(2)] for i in range(2)]
        a3 = acc(xm2)
        xm3 = [[x[i][k] + H * vm2[i][k] for k in range(2)] for i in range(2)]
        vm3 = [[v[i][k] + H * a3[i][k] for k in range(2)] for i in range(2)]
        a4 = acc(xm3)
        for i in range(2):
            for k in range(2):
                x[i][k] += H / 6 * (v[i][k] + 2 * vm[i][k] + 2 * vm2[i][k] + vm3[i][k])
                v[i][k] += H / 6 * (a1[i][k] + 2 * a2[i][k] + 2 * a3[i][k] + a4[i][k])
    return x


# Geometry: centre (5,5), separation 4.0, direction d (unit). Same construction for all runs.
DESIGN = [
    ("001", "AB", (0.6, 0.8)),
    ("002", "AC", (0.6, 0.8)),
    ("003", "BC", (0.6, 0.8)),
    ("004", "CC", (0.6, 0.8)),
    ("005", "BB", (0.6, 0.8)),
    ("006", "AB", (0.8, -0.6)),
    ("007", "AC", (0.8, -0.6)),
    ("008", "BC", (0.8, -0.6)),
]

if __name__ == "__main__":
    print("id pair dir | displacement A,B under charge-mass law | under equal-mass law")
    for rid, pair, (ux, uy) in DESIGN:
        half = 2.0
        p0 = (CENTRE[0] - half * ux, CENTRE[1] - half * uy)
        p1 = (CENTRE[0] + half * ux, CENTRE[1] + half * uy)
        xc = run(pair, p0, p1, MASS_CHARGED, G[pair])
        xe = run(pair, p0, p1, MASS_EQUAL, G[pair])
        dc = [math.dist(xc[i], [p0, p1][i]) for i in range(2)]
        de = [math.dist(xe[i], [p0, p1][i]) for i in range(2)]
        print(rid, pair, (ux, uy), "| charged dA=%.4f dB=%.4f ratio=%.3f | equal dA=%.4f dB=%.4f ratio=%.3f"
              % (dc[0], dc[1], dc[0] / dc[1], de[0], de[1], de[0] / de[1]))
        print("   start", p0, p1, "end charged", [tuple(round(c, 4) for c in p) for p in xc])
