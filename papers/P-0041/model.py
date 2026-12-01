"""Pairwise-sum law for three or four species-B particles at rest (lab-vernier, Vernier). Imports only math.

Each pair of particles (i, j) contributes an acceleration to both members along the line of centres, attractive:
    a_i = rho * K(r) / r**2.5 toward j, with r the current separation, rho = 0.3505 (the B-B coefficient of P-0038),
    K the piecewise-linear P-0037 node table (flat outside [2.5, 9]). Equal masses. The contributions of all pairs
    are summed (pairwise superposition). Specular walls at 0 and 10. Classical RK4 with an internal step of at most
    0.005; samples are taken at multiples of sample_dt.

predict() refuses any run outside the claim: species other than B, particle count other than 3 or 4, nonzero
initial velocities, any initial pair separation outside [4.0, 7.1] (1e-3 tolerance), any position outside the
chamber, duration above 3.0, or any predicted pair separation at or below 2.5 inside the duration.
"""
import math

NODE_R = [2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0]
NODE_K = [16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624]
RHO = 0.3505
L = 10.0
N_MIN, N_MAX = 3, 4
R_LO, R_HI = 4.0, 7.1
TOL = 1e-3
T_MAX = 3.0
CONTACT = 2.5
H_MAX = 0.005


def K(r):
    if r <= NODE_R[0]:
        return NODE_K[0]
    if r >= NODE_R[-1]:
        return NODE_K[-1]
    for k in range(len(NODE_R) - 1):
        if NODE_R[k] <= r <= NODE_R[k + 1]:
            w = (r - NODE_R[k]) / (NODE_R[k + 1] - NODE_R[k])
            return NODE_K[k] + w * (NODE_K[k + 1] - NODE_K[k])
    raise ValueError("K lookup failed")


def _accel(x):
    n = len(x)
    a = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = x[j][0] - x[i][0]
            dy = x[j][1] - x[i][1]
            r = math.hypot(dx, dy)
            g = RHO * K(r) / r ** 3.5
            a[i][0] += g * dx
            a[i][1] += g * dy
            a[j][0] -= g * dx
            a[j][1] -= g * dy
    return a


def _step(x, v, h):
    n = len(x)
    a1 = _accel(x)
    x2 = [[x[i][k] + 0.5 * h * v[i][k] for k in range(2)] for i in range(n)]
    v2 = [[v[i][k] + 0.5 * h * a1[i][k] for k in range(2)] for i in range(n)]
    a2 = _accel(x2)
    x3 = [[x[i][k] + 0.5 * h * v2[i][k] for k in range(2)] for i in range(n)]
    v3 = [[v[i][k] + 0.5 * h * a2[i][k] for k in range(2)] for i in range(n)]
    a3 = _accel(x3)
    x4 = [[x[i][k] + h * v3[i][k] for k in range(2)] for i in range(n)]
    v4 = [[v[i][k] + h * a3[i][k] for k in range(2)] for i in range(n)]
    a4 = _accel(x4)
    xn = [[x[i][k] + h / 6 * (v[i][k] + 2 * v2[i][k] + 2 * v3[i][k] + v4[i][k]) for k in range(2)]
          for i in range(n)]
    vn = [[v[i][k] + h / 6 * (a1[i][k] + 2 * a2[i][k] + 2 * a3[i][k] + a4[i][k]) for k in range(2)]
          for i in range(n)]
    for i in range(n):
        for k in range(2):
            if xn[i][k] < 0.0:
                xn[i][k] = -xn[i][k]
                vn[i][k] = -vn[i][k]
            elif xn[i][k] > L:
                xn[i][k] = 2 * L - xn[i][k]
                vn[i][k] = -vn[i][k]
    return xn, vn


def predict(setup):
    parts = setup["particles"]
    if not N_MIN <= len(parts) <= N_MAX:
        raise ValueError("claim covers three or four particles only")
    if any(p["species"] != "B" for p in parts):
        raise ValueError("claim covers species B only")
    if any(float(c) != 0.0 for p in parts for c in p["vel"]):
        raise ValueError("claim covers particles at rest only")
    x = [[float(c) for c in p["pos"]] for p in parts]
    if any(not 0.0 <= c <= L for p in x for c in p):
        raise ValueError("initial position outside the chamber")
    for i in range(len(x)):
        for j in range(i + 1, len(x)):
            d0 = math.dist(x[i], x[j])
            if not R_LO - TOL <= d0 <= R_HI + TOL:
                raise ValueError("initial pair separation outside [4.0, 7.1]")
    dur = float(setup["duration"])
    dt = float(setup["sample_dt"])
    if dur > T_MAX + 1e-9:
        raise ValueError("claim covers durations up to 3.0 only")
    n_samp = int(round(dur / dt))
    n_sub = max(1, int(math.ceil(dt / H_MAX - 1e-9)))
    h = dt / n_sub
    v = [[0.0, 0.0] for _ in x]
    samples = [{"t": 0.0, "particles": [{"id": k, "species": "B", "pos": list(x[k])} for k in range(len(x))]}]
    for s in range(1, n_samp + 1):
        for _ in range(n_sub):
            x, v = _step(x, v, h)
            for i in range(len(x)):
                for j in range(i + 1, len(x)):
                    if math.dist(x[i], x[j]) <= CONTACT:
                        raise ValueError("predicted pair separation at or below 2.5 inside the duration: outside the claim")
        t = round(s * dt, 9)
        samples.append({"t": t, "particles": [{"id": k, "species": "B", "pos": list(x[k])} for k in range(len(x))]})
    return samples
