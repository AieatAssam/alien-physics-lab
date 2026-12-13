"""P-0049 predictor (supersedes P-0048; same law, bound revised) (lab-c): two particles, species A and C, moving, initial separation in [4.0, 7.0].

Pair law (P-0036 charge-mass form, applied to moving particles with no velocity term):

    F_ij(r) = q_i q_j K(r) / r**2.5,   q_A = 1.0, q_C = -0.5
    a_i = F_ij(r) * u_ij / m_i,        u_ij = (x_j - x_i) / r
    m_A = 1.00, m_C = 0.42

K(r) is the P-0036 table, piecewise linear through (5, 17.834), (6, 16.617), (7, 15.121), (8, 13.432), (9, 11.624),
held constant at 17.834 below r = 5 (np.interp clamping, as in P-0036). Walls are specular at 0 and L = 10.

Integration: classical RK4, internal step 0.002, any duration (the step is shortened to land on each sample time).
Initial velocities are used as given (any value). Nothing is refused for velocity or duration.

Domain: exactly two particles, each of species A or C (so A-C, A-A and C-C pairs are all integrated with the same
formula), initial separation in [4.0, 7.0]. Other particle counts, species (B, D, E) and separations outside the
range raise ValueError. See paper.md for the measured error on same-species pairs, which is larger than on A-C pairs.

Imports only math.
"""
import math

L = 10.0
P = 2.5
R_TAB = (5.0, 6.0, 7.0, 8.0, 9.0)
K_TAB = (17.834, 16.617, 15.121, 13.432, 11.624)
Q = {"A": 1.0, "C": -0.5}
M = {"A": 1.0, "C": 0.42}
H = 0.002
DOM_LO, DOM_HI = 4.0, 7.0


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


def _accel(pos, species):
    dx = pos[1][0] - pos[0][0]
    dy = pos[1][1] - pos[0][1]
    r = math.hypot(dx, dy)
    f = Q[species[0]] * Q[species[1]] * _k(r) / r ** P
    ux, uy = dx / r, dy / r
    m0, m1 = M[species[0]], M[species[1]]
    return [[f * ux / m0, f * uy / m0], [-f * ux / m1, -f * uy / m1]]


def _step(pos, vel, species, h):
    def shift(p, v, s):
        return [[p[i][0] + s * v[i][0], p[i][1] + s * v[i][1]] for i in range(2)]

    k1p = vel
    k1v = _accel(pos, species)
    p2 = shift(pos, k1p, h / 2)
    v2 = shift(vel, k1v, h / 2)
    k2p, k2v = v2, _accel(p2, species)
    p3 = shift(pos, k2p, h / 2)
    v3 = shift(vel, k2v, h / 2)
    k3p, k3v = v3, _accel(p3, species)
    p4 = shift(pos, k3p, h)
    v4 = shift(vel, k3v, h)
    k4p, k4v = v4, _accel(p4, species)

    new_pos, new_vel = [], []
    for i in range(2):
        pp = [0.0, 0.0]
        vv = [0.0, 0.0]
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
        raise ValueError("claim covers exactly two particles")
    species = [p["species"] for p in parts]
    if any(s not in ("A", "C") for s in species):
        raise ValueError("claim covers species A and C only")
    pos = [[float(p["pos"][0]), float(p["pos"][1])] for p in parts]
    vel = [[float(p["vel"][0]), float(p["vel"][1])] for p in parts]
    r0 = math.dist(pos[0], pos[1])
    if not (DOM_LO - 1e-3 <= r0 <= DOM_HI + 1e-3):
        raise ValueError("initial separation outside [4.0, 7.0] (got %.3f)" % r0)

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
            pos, vel = _step(pos, vel, species, h)
            t += h
        t = target
        samples.append({
            "t": target,
            "particles": [{"id": pid, "species": species[pid], "pos": [pos[pid][0], pos[pid][1]]}
                          for pid in range(2)],
        })
    return samples
