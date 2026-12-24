"""Two-body short-range pair law with a bounded scale (lab-c, Nullius).

Each pair i, j exerts equal and opposite forces along the line of centres:
    |F| = s(r) * q_i * q_j * K(r) / r**2.5,   attractive when q_i * q_j > 0,
with K(r) the piecewise-linear P-0036 table (nodes 5..9, held constant below 5 and above 9),
and the bounded short-range scale  s(r) = min(1, 0.39 + 0.30 r),  r floored at 0.5 (force cap).
Particle i has inertial mass m_i, acceleration F / m_i.
Charges q_A = 1, q_B = 0.5, q_C = -0.5; masses m_A = 1, m_B = 0.72, m_C = 0.42.
Specular walls at 0 and L = 10. RK4 with internal step 1e-3. Imports only numpy and math.

Domain: one or two particles of species A, B or C, any initial velocities, initial separation in
[0.5, 2.5] when two particles are present, any duration (integrated, no refusal). Accuracy is
claimed for observation windows up to t = 2; no accuracy claim is made beyond that.
"""
import math

L = 10.0
R_TAB = [5.0, 6.0, 7.0, 8.0, 9.0]
K_TAB = [17.834, 16.617, 15.121, 13.432, 11.624]
Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.0, "B": 0.72, "C": 0.42}
H = 0.001
R_LO, R_HI = 0.5, 2.5


def _k(r):
    if r <= R_TAB[0]:
        return K_TAB[0]
    if r >= R_TAB[-1]:
        return K_TAB[-1]
    for i in range(len(R_TAB) - 1):
        if R_TAB[i] <= r <= R_TAB[i + 1]:
            f = (r - R_TAB[i]) / (R_TAB[i + 1] - R_TAB[i])
            return K_TAB[i] + f * (K_TAB[i + 1] - K_TAB[i])
    return K_TAB[-1]


def _scale(r):
    return min(1.0, 0.39 + 0.30 * r)


def _accel(p, qq, m0, m1):
    dx, dy = p[1][0] - p[0][0], p[1][1] - p[0][1]
    d = math.hypot(dx, dy)
    r = max(d, 0.5)
    f = _scale(r) * qq * _k(r) / r ** 2.5
    ux, uy = (dx / d, dy / d) if d > 0 else (0.0, 0.0)
    return [[f * ux / m0, f * uy / m0], [-f * ux / m1, -f * uy / m1]]


def _step(pos, vel, h, qq, m0, m1):
    def lin(a, b, s):
        return [[a[i][k] + s * b[i][k] for k in range(2)] for i in range(2)]
    a1 = _accel(pos, qq, m0, m1)
    x2, v2 = lin(pos, vel, h / 2), lin(vel, a1, h / 2)
    a2 = _accel(x2, qq, m0, m1)
    x3, v3 = lin(pos, v2, h / 2), lin(vel, a2, h / 2)
    a3 = _accel(x3, qq, m0, m1)
    x4, v4 = lin(pos, v3, h), lin(vel, a3, h)
    a4 = _accel(x4, qq, m0, m1)
    pos = [[pos[i][k] + h / 6 * (vel[i][k] + 2 * v2[i][k] + 2 * v3[i][k] + v4[i][k]) for k in range(2)] for i in range(2)]
    vel = [[vel[i][k] + h / 6 * (a1[i][k] + 2 * a2[i][k] + 2 * a3[i][k] + a4[i][k]) for k in range(2)] for i in range(2)]
    for i in range(2):
        for k in range(2):
            if pos[i][k] < 0.0:
                pos[i][k] = -pos[i][k]
                vel[i][k] = -vel[i][k]
            elif pos[i][k] > L:
                pos[i][k] = 2 * L - pos[i][k]
                vel[i][k] = -vel[i][k]
    return pos, vel


def predict(setup):
    parts = setup["particles"]
    if len(parts) not in (1, 2):
        raise ValueError("claim covers one or two particles")
    sp = [p["species"] for p in parts]
    if any(s not in Q for s in sp):
        raise ValueError("claim covers species A, B, C")
    pos = [[float(p["pos"][0]), float(p["pos"][1])] for p in parts]
    vel = [[float(p["vel"][0]), float(p["vel"][1])] for p in parts]
    if len(parts) == 1:
        # single particle: the second body is a non-interacting placeholder
        pos.append([pos[0][0] + 100.0, pos[0][1]])
        vel.append([0.0, 0.0])
        sp = [sp[0], sp[0]]
        qq = 0.0
    else:
        r0 = math.dist(pos[0], pos[1])
        if not (R_LO - 1e-9 <= r0 <= R_HI + 1e-9):
            raise ValueError("initial separation outside [0.5, 2.5]")
        qq = Q[sp[0]] * Q[sp[1]]
    m0, m1 = M[sp[0]], M[sp[1]]
    dur = float(setup["duration"])
    dt = float(setup["sample_dt"])
    n_samp = int(round(dur / dt))
    samples = []
    t = 0.0
    for i in range(n_samp + 1):
        target = round(i * dt, 9)
        while t < target - 1e-12:
            h = min(H, target - t)
            pos, vel = _step(pos, vel, h, qq, m0, m1)
            t += h
        t = target
        ps = [{"id": pid, "species": sp[pid], "pos": [pos[pid][0], pos[pid][1]]} for pid in range(len(parts))]
        samples.append({"t": target, "particles": ps})
    return samples
