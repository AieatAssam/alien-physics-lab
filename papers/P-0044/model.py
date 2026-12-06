"""P-0044 predictor (lab-a): species A, B and C, up to 3 particles, initial pair separations in [5, 9].

Central pair law with a piecewise-linear table K(r) at exponent P = 2.5:

    a_i = (q_i q_j K(r) / r^2.5) / m_i   directed along the separation, attractive for q_i q_j > 0,
    r = current separation, K(r) linear between the nodes below, clamped at the ends.
    q = {A: 1.0, B: 0.5, C: -0.5}, m = {A: 1.0, B: 0.72, C: 0.42}.

Velocities are used as given (any value). Specular walls at 0 and L = 10. Integration is RK4 with internal step 0.002,
so any duration is integrated. No claim is made after a pair separation falls below 5 (the table is not measured there);
the force uses a floor of r = 0.5 only to keep the integration finite.

Domain (inputs outside raise ValueError): species in {A, B, C}; 1 to 3 particles; every initial pairwise distance in [5, 9].
Imports only math.
"""
import math

L = 10.0
P = 2.5
R_TAB = (5.0, 6.0, 7.0, 8.0, 9.0)
K_TAB = (17.834, 16.617, 15.121, 13.432, 11.624)
Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.0, "B": 0.72, "C": 0.42}
H = 0.002
R_FLOOR = 0.5
DOM_LO, DOM_HI = 5.0, 9.0
N_MAX = 3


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
    n = len(pos)
    a = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = pos[j][0] - pos[i][0]
            dy = pos[j][1] - pos[i][1]
            r = math.hypot(dx, dy)
            rr = max(r, R_FLOOR)
            f = Q[species[i]] * Q[species[j]] * _k(rr) / rr ** P
            ux, uy = dx / r, dy / r
            a[i][0] += f * ux / M[species[i]]
            a[i][1] += f * uy / M[species[i]]
            a[j][0] -= f * ux / M[species[j]]
            a[j][1] -= f * uy / M[species[j]]
    return a


def _step(pos, vel, species, h):
    n = len(pos)

    def shifted(p, v, s):
        return ([[p[i][k] + s * v[i][k] for k in range(2)] for i in range(n)])

    k1v = _accel(pos, species)
    k1p = vel
    p2 = shifted(pos, k1p, h / 2)
    v2 = shifted(vel, k1v, h / 2)
    k2v = _accel(p2, species)
    k2p = v2
    p3 = shifted(pos, k2p, h / 2)
    v3 = shifted(vel, k2v, h / 2)
    k3v = _accel(p3, species)
    k3p = v3
    p4 = shifted(pos, k3p, h)
    v4 = shifted(vel, k3v, h)
    k4v = _accel(p4, species)
    k4p = v4

    new_pos, new_vel = [], []
    for i in range(n):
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
    if not 1 <= len(parts) <= N_MAX:
        raise ValueError("claim covers 1 to 3 particles")
    species = [p["species"] for p in parts]
    if any(s not in Q for s in species):
        raise ValueError("claim covers species A, B and C only")
    pos = [[float(p["pos"][0]), float(p["pos"][1])] for p in parts]
    vel = [[float(p["vel"][0]), float(p["vel"][1])] for p in parts]
    for i in range(len(pos)):
        for j in range(i + 1, len(pos)):
            r0 = math.dist(pos[i], pos[j])
            if not DOM_LO - 1e-3 <= r0 <= DOM_HI + 1e-3:
                raise ValueError("initial pair separation outside [5, 9]")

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
                          for pid in range(len(pos))],
        })
    return samples
