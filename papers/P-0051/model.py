"""Charge-mass pair law, all species A, B, C (lab-vernier, 2026-12-14). Self-contained; imports only math.

Acceleration on particle i from particle j, along u_{i->j} = (x_j - x_i)/r:
    a_i += (Q_i Q_j / M_i) * K(r) / r**2.5 * u_{i->j}
Q = {A: 1.0, B: 0.5, C: -0.5}, M = {A: 1.00, B: 0.72, C: 0.42}. Negative product -> repulsive, positive -> attractive.
K(r): piecewise linear through NODES (the unified A-C table of 2026-12-13), held at the end values outside [1.5, 7].
Walls at 0 and 10 reflect specularly. No velocity term. RK4 with internal step H (shortened to hit sample times).

Status: A-C validated (2026-12-13). B-C validated for at-rest/moving sep 1.5-3.5, T<=5; B-C long runs under test
(2026-12-14 r1 009-011). A-A, C-C, A-B and B-B are PREDICTIONS of the same form, not yet validated.
predict(setup) integrates any number of particles and any species in A, B, C; it never refuses.
"""
import math

L = 10.0
H = 0.002
Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.0, "B": 0.72, "C": 0.42}
NODES = [1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0, 6.5, 7.0]
K_NODES = [12.523829330626892, 17.06235708591569, 17.114604301273943, 18.95508898226771, 18.14687163835145,
           18.673805190257458, 17.578060969510123, 17.68400315512907, 16.812463583826897, 18.67212039006758,
           12.73005672573783, 13.667928224755933]


def K(r):
    if r <= NODES[0]:
        return K_NODES[0]
    if r >= NODES[-1]:
        return K_NODES[-1]
    for i in range(len(NODES) - 1):
        if NODES[i] <= r <= NODES[i + 1]:
            t = (r - NODES[i]) / (NODES[i + 1] - NODES[i])
            return K_NODES[i] + t * (K_NODES[i + 1] - K_NODES[i])
    return K_NODES[-1]


def accel(pos, sp):
    n = len(pos)
    acc = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = pos[j][0] - pos[i][0]
            dy = pos[j][1] - pos[i][1]
            r = math.hypot(dx, dy)
            ux, uy = dx / r, dy / r
            h = K(r) / r ** 2.5
            ci = Q[sp[i]] * Q[sp[j]] / M[sp[i]]
            cj = Q[sp[j]] * Q[sp[i]] / M[sp[j]]
            acc[i][0] += ci * h * ux
            acc[i][1] += ci * h * uy
            acc[j][0] -= cj * h * ux
            acc[j][1] -= cj * h * uy
    return acc


def _shift(p, v, s):
    return [[p[i][0] + s * v[i][0], p[i][1] + s * v[i][1]] for i in range(len(p))]


def step(pos, vel, sp, h):
    k1p, k1v = vel, accel(pos, sp)
    p2, v2 = _shift(pos, k1p, h / 2), _shift(vel, k1v, h / 2)
    k2p, k2v = v2, accel(p2, sp)
    p3, v3 = _shift(pos, k2p, h / 2), _shift(vel, k2v, h / 2)
    k3p, k3v = v3, accel(p3, sp)
    p4, v4 = _shift(pos, k3p, h), _shift(vel, k3v, h)
    k4p, k4v = v4, accel(p4, sp)
    new_pos, new_vel = [], []
    for i in range(len(pos)):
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
    sp = [p["species"] for p in parts]
    pos = [[float(p["pos"][0]), float(p["pos"][1])] for p in parts]
    vel = [[float(p["vel"][0]), float(p["vel"][1])] for p in parts]
    dur, dt = float(setup["duration"]), float(setup["sample_dt"])
    n_samp = int(round(dur / dt))
    out, t = [], 0.0
    for i in range(n_samp + 1):
        target = round(i * dt, 9)
        while t < target - 1e-12:
            h = min(H, target - t)
            pos, vel = step(pos, vel, sp, h)
            t += h
        t = target
        out.append({"t": target, "particles": [{"id": k, "species": sp[k], "pos": [pos[k][0], pos[k][1]]}
                                               for k in range(len(parts))]})
    return out
