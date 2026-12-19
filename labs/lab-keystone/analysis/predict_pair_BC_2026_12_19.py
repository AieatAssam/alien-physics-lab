"""Pre-registered predictor for two-particle REPULSIVE mixed pairs, species B and C (lab-keystone, 2026-12-19).

Pair law, P-0036 charge-mass form (q_i q_j K(r) / r^2.5 along the line of centres, divided by m_i), applied to moving
particles with no velocity term, as P-0048 does for A-C:

    q_A = 1.0, q_B = 0.5, q_C = -0.5
    m_A = 1.00, m_B = 0.72, m_C = 0.42
    K(r): P-0048 table (17.834 at r <= 5, 16.617 at 6, 15.121 at 7, 13.432 at 8, 11.624 at 9, linear between)

For B-C the product q_B q_C = -0.25 < 0, so the pair repels. This file is scoped to the B-C pair only: it raises
ValueError for any other species combination, including B-B and C-C (attractive, close-pass problem).
Walls are specular at 0 and L = 10. Integration: classical RK4, internal step 0.002 (sample_dt must be a
multiple of 0.002). Any initial velocity and any duration are accepted.

Usage: python3 -I predict_pair_BC_2026_12_19.py <request.json> [...]   (prints predicted sample positions as JSON)
Imports only math, json, sys.
"""
import json
import math
import sys

L = 10.0
P = 2.5
R_TAB = (5.0, 6.0, 7.0, 8.0, 9.0)
K_TAB = (17.834, 16.617, 15.121, 13.432, 11.624)
Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.00, "B": 0.72, "C": 0.42}
H = 0.002
ALLOWED = {frozenset(("B", "C"))}


def _k(r):
    if r <= R_TAB[0]:
        return K_TAB[0]
    if r >= R_TAB[-1]:
        return K_TAB[-1]
    for i in range(len(R_TAB) - 1):
        if R_TAB[i] <= r <= R_TAB[i + 1]:
            t = (r - R_TAB[i]) / (R_TAB[i + 1] - R_TAB[i])
            return K_TAB[i] + t * (K_TAB[i + 1] - K_TAB[i])
    return K_TAB[-1]


def _accel(pos, sp):
    dx = pos[1][0] - pos[0][0]
    dy = pos[1][1] - pos[0][1]
    r = math.hypot(dx, dy)
    f = Q[sp[0]] * Q[sp[1]] * _k(r) / r ** P
    ux, uy = dx / r, dy / r
    m0, m1 = M[sp[0]], M[sp[1]]
    return [[f * ux / m0, f * uy / m0], [-f * ux / m1, -f * uy / m1]]


def _step(pos, vel, sp, h):
    def shift(p, v, s):
        return [[p[i][0] + s * v[i][0], p[i][1] + s * v[i][1]] for i in range(2)]

    k1p, k1v = vel, _accel(pos, sp)
    p2, v2 = shift(pos, k1p, h / 2), shift(vel, k1v, h / 2)
    k2p, k2v = v2, _accel(p2, sp)
    p3, v3 = shift(pos, k2p, h / 2), shift(vel, k2v, h / 2)
    k3p, k3v = v3, _accel(p3, sp)
    p4, v4 = shift(pos, k3p, h), shift(vel, k3v, h)
    k4p, k4v = v4, _accel(p4, sp)
    new_pos, new_vel = [], []
    for i in range(2):
        pp, vv = [0.0, 0.0], [0.0, 0.0]
        for k in range(2):
            pp[k] = pos[i][k] + h / 6 * (k1p[i][k] + 2 * k2p[i][k] + 2 * k3p[i][k] + k4p[i][k])
            vv[k] = vel[i][k] + h / 6 * (k1v[i][k] + 2 * k2v[i][k] + 2 * k3v[i][k] + k4v[i][k])
            if pp[k] < 0.0:
                pp[k], vv[k] = -pp[k], -vv[k]
            elif pp[k] > L:
                pp[k], vv[k] = 2 * L - pp[k], -vv[k]
        new_pos.append(pp)
        new_vel.append(vv)
    return new_pos, new_vel


def predict(setup):
    parts = setup["particles"]
    if len(parts) != 2:
        raise ValueError("this predictor covers exactly two particles")
    sp = [p["species"] for p in parts]
    if frozenset(sp) not in ALLOWED or sp[0] == sp[1]:
        raise ValueError("this predictor covers only B-C pairs")
    pos = [list(map(float, p["pos"])) for p in parts]
    vel = [list(map(float, p["vel"])) for p in parts]
    T = float(setup["duration"])
    dt = float(setup["sample_dt"])
    per = int(round(dt / H))
    n_samp = int(round(T / dt))
    out = [{"t": 0.0, "particles": [list(pos[0]), list(pos[1])]}]
    n_steps = 0
    for s in range(1, n_samp + 1):
        for _ in range(per):
            pos, vel = _step(pos, vel, sp, H)
            n_steps += 1
        out.append({"t": round(s * dt, 10), "particles": [list(pos[0]), list(pos[1])]})
    return out


if __name__ == "__main__":
    for path in sys.argv[1:]:
        with open(path) as f:
            req = json.load(f)
        print(json.dumps({"request_id": req["request_id"], "samples": predict(req["setup"])}))
