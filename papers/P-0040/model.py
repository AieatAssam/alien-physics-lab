"""Pure pairwise-sum law for sixteen B particles at rest (lab-b, Icarus). Imports only math.

Acceleration of particle i from particle j: rho * K(r) / r^2.5, along the line of centres, attractive.
rho = 0.3505 (B-B coefficient, per particle, in units of the A-A table K), K = P-0037 node table,
piecewise linear, flat outside 2.5 to 9. Equal masses. Specular walls at 0 and 10.
Integration: classical RK4 with an internal step of at most 0.005. Samples at multiples of sample_dt.
predict() refuses any run outside the claim: species other than B, particle count other than 16,
initial velocities not zero, any initial pair separation outside [3.0, 13.6] (with a 1e-6 tolerance),
duration above 1.0, or any predicted pair separation at or below 2.5.
"""
import math

NODE_R = [2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0]
NODE_K = [16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624]
RHO = 0.3505
L = 10.0
R_LO, R_HI = 3.0, 13.6
TOL = 1e-6
T_MAX = 1.0
CONTACT = 2.5
H_MAX = 0.005
N_REQ = 16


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
    mind = float("inf")
    for i in range(n):
        for j in range(i + 1, n):
            dx = x[j][0] - x[i][0]
            dy = x[j][1] - x[i][1]
            r = math.hypot(dx, dy)
            mind = min(mind, r)
            g = RHO * K(r) / r ** 3.5
            a[i][0] += g * dx
            a[i][1] += g * dy
            a[j][0] -= g * dx
            a[j][1] -= g * dy
    return a, mind


def _step(x, v, h):
    n = len(x)
    a1, _ = _accel(x)
    x2 = [[x[i][k] + 0.5 * h * v[i][k] for k in range(2)] for i in range(n)]
    v2 = [[v[i][k] + 0.5 * h * a1[i][k] for k in range(2)] for i in range(n)]
    a2, _ = _accel(x2)
    x3 = [[x[i][k] + 0.5 * h * v2[i][k] for k in range(2)] for i in range(n)]
    v3 = [[v[i][k] + 0.5 * h * a2[i][k] for k in range(2)] for i in range(n)]
    a3, _ = _accel(x3)
    x4 = [[x[i][k] + h * v3[i][k] for k in range(2)] for i in range(n)]
    v4 = [[v[i][k] + h * a3[i][k] for k in range(2)] for i in range(n)]
    a4, _ = _accel(x4)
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
    if len(parts) != N_REQ:
        raise ValueError("claim covers sixteen particles only")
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
                raise ValueError("initial pair separation outside [3.0, 13.6]")
    dur = float(setup["duration"])
    dt = float(setup["sample_dt"])
    if dur > T_MAX + 1e-9:
        raise ValueError("claim covers durations up to 1.0 only")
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
                        raise ValueError("predicted pair separation at or below 2.5: outside the claim")
        t = round(s * dt, 9)
        samples.append({"t": t, "particles": [{"id": k, "species": "B", "pos": list(x[k])} for k in range(len(x))]})
    return samples
