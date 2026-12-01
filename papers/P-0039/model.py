"""Charge-mass pair law for species A and B (lab-a, Plumbline). Imports only math.

Pairwise force on i from j (attraction for g > 0): F_ij = g_ij * K(r) / r^2.5, along the line of centres.
Acceleration of i is the sum over j of F_ij / m_i, with masses m_A = 1.0, m_B = 0.72 and
couplings g_AA = 1.00, g_AB = 0.50, g_BB = 0.25 (g_ij = q_i q_j with q_A = 1, q_B = 0.5).
K(r) is the piecewise-linear table through the P-0037 nodes (flat outside the nodes).
Integration: classical RK4 with an internal step of at most 0.005. Samples at multiples of sample_dt.
predict() refuses any run outside the claim: species other than A or B, more than 4 particles,
initial velocities not zero, any initial pair separation outside [3.9, 7.1], or any predicted pair
separation at or below 2.5 inside the duration.
"""
import math

R_T = [2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0]
K_T = [16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624]
MASS = {"A": 1.0, "B": 0.72}
G = {"AA": 1.00, "AB": 0.50, "BB": 0.25}
R_LO, R_HI = 3.9, 7.1
CONTACT = 2.5
H_MAX = 0.005
TOL = 1e-3


def K(r):
    if r <= R_T[0]:
        return K_T[0]
    if r >= R_T[-1]:
        return K_T[-1]
    for i in range(len(R_T) - 1):
        if R_T[i] <= r <= R_T[i + 1]:
            f = (r - R_T[i]) / (R_T[i + 1] - R_T[i])
            return K_T[i] + f * (K_T[i + 1] - K_T[i])
    raise ValueError("K lookup failed")


def _g(si, sj):
    key = si + sj
    return G[key] if key in G else G[sj + si]


def _accel(x, species):
    n = len(x)
    a = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = x[j][0] - x[i][0]
            dy = x[j][1] - x[i][1]
            r = math.hypot(dx, dy)
            F = _g(species[i], species[j]) * K(r) / r ** 2.5
            ux, uy = dx / r, dy / r
            a[i][0] += F * ux / MASS[species[i]]
            a[i][1] += F * uy / MASS[species[i]]
            a[j][0] -= F * ux / MASS[species[j]]
            a[j][1] -= F * uy / MASS[species[j]]
    return a


def _step(x, v, species, h):
    n = len(x)
    a1 = _accel(x, species)
    x2 = [[x[i][k] + 0.5 * h * v[i][k] for k in range(2)] for i in range(n)]
    v2 = [[v[i][k] + 0.5 * h * a1[i][k] for k in range(2)] for i in range(n)]
    a2 = _accel(x2, species)
    x3 = [[x[i][k] + 0.5 * h * v2[i][k] for k in range(2)] for i in range(n)]
    v3 = [[v[i][k] + 0.5 * h * a2[i][k] for k in range(2)] for i in range(n)]
    a3 = _accel(x3, species)
    x4 = [[x[i][k] + h * v3[i][k] for k in range(2)] for i in range(n)]
    v4 = [[v[i][k] + h * a3[i][k] for k in range(2)] for i in range(n)]
    a4 = _accel(x4, species)
    xn = [[x[i][k] + h / 6 * (v[i][k] + 2 * v2[i][k] + 2 * v3[i][k] + v4[i][k]) for k in range(2)] for i in range(n)]
    vn = [[v[i][k] + h / 6 * (a1[i][k] + 2 * a2[i][k] + 2 * a3[i][k] + a4[i][k]) for k in range(2)] for i in range(n)]
    return xn, vn


def predict(setup):
    parts = setup["particles"]
    if not 2 <= len(parts) <= 4:
        raise ValueError("claim covers 2 to 4 particles")
    species = [p["species"] for p in parts]
    if any(s not in ("A", "B") for s in species):
        raise ValueError("claim covers species A and B only")
    if any(float(c) != 0.0 for p in parts for c in p["vel"]):
        raise ValueError("claim covers particles at rest only")
    x = [[float(c) for c in p["pos"]] for p in parts]
    if any(not 0.0 <= c <= 10.0 for p in x for c in p):
        raise ValueError("initial position outside the chamber")
    for i in range(len(x)):
        for j in range(i + 1, len(x)):
            d0 = math.dist(x[i], x[j])
            if not R_LO - TOL <= d0 <= R_HI + TOL:
                raise ValueError("initial pair separation outside [3.9, 7.1]")
    dur = float(setup["duration"])
    dt = float(setup["sample_dt"])
    n_samp = int(round(dur / dt))
    n_sub = max(1, int(math.ceil(dt / H_MAX - 1e-9)))
    h = dt / n_sub
    v = [[0.0, 0.0] for _ in x]
    samples = [{"t": 0.0, "particles": [{"id": k, "species": species[k], "pos": list(x[k])} for k in range(len(x))]}]
    for s in range(1, n_samp + 1):
        for _ in range(n_sub):
            x, v = _step(x, v, species, h)
            for i in range(len(x)):
                for j in range(i + 1, len(x)):
                    if math.dist(x[i], x[j]) <= CONTACT:
                        raise ValueError("predicted pair separation at or below 2.5 inside the duration: outside the claim")
        t = round(s * dt, 9)
        samples.append({"t": t, "particles": [{"id": k, "species": species[k], "pos": list(x[k])} for k in range(len(x))]})
    return samples
