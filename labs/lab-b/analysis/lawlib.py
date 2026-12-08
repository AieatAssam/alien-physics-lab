"""lab-b pair-law library (plain math, run with python3 -I).

Law (shared with P-0044 lab-a and P-0037 lab-keystone K table):
  a_i = (q_i q_j K(r) / r^2.5) / m_i along the separation, attractive for q_i q_j > 0.
  q = {A 1.0, B 0.5, C -0.5}, m = {A 1.0, B 0.72, C 0.42}.
  K(r): piecewise linear through nodes below, flat outside [2.5, 9].
  Walls specular at 0 and L = 10. RK4, internal step H.
"""
import math

L = 10.0
P = 2.5
Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.0, "B": 0.72, "C": 0.42}
R_NODES = [2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0]
K_NODES = [16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624]


def K(r, mode="flat"):
    if r >= R_NODES[-1]:
        return K_NODES[-1]
    if r <= R_NODES[0]:
        if mode == "sqrt":
            return K_NODES[0] * math.sqrt(r / R_NODES[0])
        return K_NODES[0]
    for i in range(len(R_NODES) - 1):
        if R_NODES[i] <= r <= R_NODES[i + 1]:
            f = (r - R_NODES[i]) / (R_NODES[i + 1] - R_NODES[i])
            return K_NODES[i] + f * (K_NODES[i + 1] - K_NODES[i])
    return K_NODES[-1]


def accel(pos, species, mode="flat", rfloor=0.3):
    n = len(pos)
    a = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = pos[j][0] - pos[i][0]
            dy = pos[j][1] - pos[i][1]
            r = math.hypot(dx, dy)
            rr = max(r, rfloor)
            f = Q[species[i]] * Q[species[j]] * K(rr, mode) / rr ** P
            ux, uy = dx / r, dy / r
            a[i][0] += f * ux / M[species[i]]
            a[i][1] += f * uy / M[species[i]]
            a[j][0] -= f * ux / M[species[j]]
            a[j][1] -= f * uy / M[species[j]]
    return a


def step(pos, vel, species, h, mode="flat"):
    n = len(pos)

    def sh(p, v, s):
        return [[p[i][k] + s * v[i][k] for k in range(2)] for i in range(n)]

    a1 = accel(pos, species, mode)
    p2, v2 = sh(pos, vel, h / 2), sh(vel, a1, h / 2)
    a2 = accel(p2, species, mode)
    p3, v3 = sh(pos, v2, h / 2), sh(vel, a2, h / 2)
    a3 = accel(p3, species, mode)
    p4, v4 = sh(pos, v3, h), sh(vel, a3, h)
    a4 = accel(p4, species, mode)
    np_, nv = [], []
    for i in range(n):
        pp, vv = [0.0, 0.0], [0.0, 0.0]
        for k in range(2):
            pp[k] = pos[i][k] + h / 6 * (vel[i][k] + 2 * v2[i][k] + 2 * v3[i][k] + v4[i][k])
            vv[k] = vel[i][k] + h / 6 * (a1[i][k] + 2 * a2[i][k] + 2 * a3[i][k] + a4[i][k])
            if pp[k] < 0.0:
                pp[k], vv[k] = -pp[k], -vv[k]
            elif pp[k] > L:
                pp[k], vv[k] = 2 * L - pp[k], -vv[k]
        np_.append(pp)
        nv.append(vv)
    return np_, nv


def simulate(pos0, vel0, species, times, mode="flat", H=0.002):
    """Return predicted positions at each time in `times` (sorted, starting at 0)."""
    pos = [list(map(float, p)) for p in pos0]
    vel = [list(map(float, v)) for v in vel0]
    out = []
    t = 0.0
    for target in times:
        while t < target - 1e-12:
            h = min(H, target - t)
            pos, vel = step(pos, vel, species, h, mode)
            t += h
        t = target
        out.append([list(p) for p in pos])
    return out


def load_request(path):
    import json
    d = json.load(open(path))
    parts = d["setup"]["particles"]
    return ([p["pos"] for p in parts], [p["vel"] for p in parts],
            [p["species"] for p in parts], d["setup"]["duration"], d["setup"]["sample_dt"])


def load_result(path):
    import json
    d = json.load(open(path))
    return d


def score(path_req, path_res, mode="flat", tmax=None):
    """RMSE/L over samples (optionally t <= tmax) between simulated and measured positions."""
    import json
    pos0, vel0, sp, dur, dt = load_request(path_req)
    res = json.load(open(path_res))
    samples = [s for s in res.get("samples", []) if tmax is None or s["t"] <= tmax + 1e-9]
    times = [s["t"] for s in samples]
    pred = simulate(pos0, vel0, sp, times, mode)
    se, n = 0.0, 0
    per_t = []
    for s, pp in zip(samples, pred):
        e2 = 0.0
        for obs in s["particles"]:
            i = obs["id"]
            dx = pp[i][0] - obs["pos"][0]
            dy = pp[i][1] - obs["pos"][1]
            e2 += dx * dx + dy * dy
            se += dx * dx + dy * dy
            n += 2
        per_t.append((s["t"], math.sqrt(e2 / (2 * len(s["particles"]))) / L))
    rmse = math.sqrt(se / n) / L if n else float("nan")
    # minimum measured separation
    mind = float("inf")
    tmin = None
    for s in samples:
        ps = s["particles"]
        for a in range(len(ps)):
            for b in range(a + 1, len(ps)):
                d = math.dist(ps[a]["pos"], ps[b]["pos"])
                if d < mind:
                    mind, tmin = d, s["t"]
    return {"rmse_over_L": rmse, "min_sep_meas": mind, "t_min": tmin, "n_samp": len(samples), "per_t": per_t}
