"""P-0060 predictor (lab-keystone): pair-sum law for species A, B, C, 1 to 8 particles, pairwise separations 3.5 to 9.
Same law, K table and constants as P-0057; the only change is the particle-count guard (1 to 8 instead of 1 to 4).
Claim is the full-duration bound RMSE/L <= 0.6 up to T 30;
no clean-run restriction, no claim beyond T 30. Imports only math.
"""
import math

L = 10.0
P = 2.5
NODE_R = [2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0]
NODE_K = [16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624]
Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.0, "B": 0.72, "C": 0.42}
H = 0.002
R_FLOOR = 0.5
DOM_LO, DOM_HI = 3.5, 9.0
N_MAX = 8


def _k(r):
    if r <= NODE_R[0]:
        return NODE_K[0]
    if r >= NODE_R[-1]:
        return NODE_K[-1]
    for i in range(len(NODE_R) - 1):
        if NODE_R[i] <= r <= NODE_R[i + 1]:
            w = (r - NODE_R[i]) / (NODE_R[i + 1] - NODE_R[i])
            return NODE_K[i] + w * (NODE_K[i + 1] - NODE_K[i])
    return NODE_K[-1]


def _accel(pos, sp):
    n = len(pos)
    a = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = pos[j][0] - pos[i][0]
            dy = pos[j][1] - pos[i][1]
            r = math.hypot(dx, dy)
            if r < 1e-12:
                continue
            rr = max(r, R_FLOOR)
            f = Q[sp[i]] * Q[sp[j]] * _k(rr) / rr ** P
            ux, uy = dx / r, dy / r
            a[i][0] += f * ux / M[sp[i]]
            a[i][1] += f * uy / M[sp[i]]
            a[j][0] -= f * ux / M[sp[j]]
            a[j][1] -= f * uy / M[sp[j]]
    return a


def _step(pos, vel, sp, h):
    n = len(pos)

    def shift(p, v, s):
        return [[p[i][k] + s * v[i][k] for k in range(2)] for i in range(n)]

    a1 = _accel(pos, sp)
    p2, v2 = shift(pos, vel, h / 2), shift(vel, a1, h / 2)
    a2 = _accel(p2, sp)
    p3, v3 = shift(pos, v2, h / 2), shift(vel, a2, h / 2)
    a3 = _accel(p3, sp)
    p4, v4 = shift(pos, v3, h), shift(vel, a3, h)
    a4 = _accel(p4, sp)
    new_pos, new_vel = [], []
    for i in range(n):
        pp, vv = [0.0, 0.0], [0.0, 0.0]
        for k in range(2):
            x = pos[i][k] + h / 6 * (vel[i][k] + 2 * v2[i][k] + 2 * v3[i][k] + v4[i][k])
            u = vel[i][k] + h / 6 * (a1[i][k] + 2 * a2[i][k] + 2 * a3[i][k] + a4[i][k])
            if x < 0.0:
                x, u = -x, -u
            elif x > L:
                x, u = 2 * L - x, -u
            pp[k], vv[k] = x, u
        new_pos.append(pp)
        new_vel.append(vv)
    return new_pos, new_vel


def predict(setup):
    parts = setup["particles"]
    if not 1 <= len(parts) <= N_MAX:
        raise ValueError("claim covers 1 to 8 particles")
    sp = [p["species"] for p in parts]
    if any(s not in Q for s in sp):
        raise ValueError("claim covers species A, B and C")
    pos = [[float(p["pos"][0]), float(p["pos"][1])] for p in parts]
    vel = [[float(p["vel"][0]), float(p["vel"][1])] for p in parts]
    for i in range(len(pos)):
        for j in range(i + 1, len(pos)):
            r0 = math.dist(pos[i], pos[j])
            if not DOM_LO - 1e-3 <= r0 <= DOM_HI + 1e-3:
                raise ValueError("initial pair separation outside [3.5, 9]")
    dur = float(setup["duration"])
    dt = float(setup["sample_dt"])
    if dur <= 0 or dt <= 0:
        raise ValueError("duration and sample_dt must be positive")
    n_samp = int(round(dur / dt))
    samples = []
    t = 0.0
    for i in range(n_samp + 1):
        target = round(i * dt, 9)
        while t < target - 1e-12:
            h = min(H, target - t)
            pos, vel = _step(pos, vel, sp, h)
            t += h
        t = target
        samples.append({"t": target, "particles": [
            {"id": k, "species": sp[k], "pos": [float(pos[k][0]), float(pos[k][1])]} for k in range(len(pos))]})
    return samples
