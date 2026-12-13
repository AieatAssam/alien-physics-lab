"""P-0049 predictor (lab-vernier): two particles, species A and C, moving, initial separation in [1.5, 7.0].

Pair law (one unified law, fitted to all A-C two-body runs of lab-vernier, 2026-12-10 to 2026-12-13):

    a_A = c_A * K(r) / r**2.5 * u,     a_C = c_C * K(r) / r**2.5 * (-u),     u = (x_C - x_A) / r
    c_A = -0.5031, c_C = -1.1927   (c_C / c_A = 2.3706; mass ratio m_A/m_C = 1/0.42 = 2.381)
    K(r): piecewise linear through the nodes below, held at the end values outside [1.5, 7.0].

Negative coefficients repel. Walls at 0 and L = 10 reflect specularly. No velocity term.
Integration: classical RK4, internal step 0.002 (shortened to land on each sample time). Any initial velocity and any
duration are integrated, not refused. Imports only math.

Domain: exactly two particles, one A and one C; initial separation in [1.5, 7.0]. Other particle counts, other species
pairs (including A-A, C-C and any B), and initial separations outside the range raise ValueError.
"""
import math

L = 10.0
H = 0.002
C_A = -0.5031333359424958
C_C = -1.1927063585407036
NODES = [1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0, 6.5, 7.0]
K_NODES = [12.523829330626892, 17.06235708591569, 17.114604301273943, 18.95508898226771, 18.14687163835145, 18.673805190257458, 17.578060969510123, 17.68400315512907, 16.812463583826897, 18.67212039006758, 12.73005672573783, 13.667928224755933]
DOM_LO, DOM_HI = 1.5, 7.0


def _k(r):
    if r <= NODES[0]:
        return K_NODES[0]
    if r >= NODES[-1]:
        return K_NODES[-1]
    for i in range(len(NODES) - 1):
        if NODES[i] <= r <= NODES[i + 1]:
            t = (r - NODES[i]) / (NODES[i + 1] - NODES[i])
            return K_NODES[i] + t * (K_NODES[i + 1] - K_NODES[i])
    return K_NODES[-1]


def _accel(pos, species):
    dx = pos[1][0] - pos[0][0]
    dy = pos[1][1] - pos[0][1]
    r = math.hypot(dx, dy)
    ux, uy = dx / r, dy / r
    h = _k(r) / r ** 2.5
    c = {"A": C_A, "C": C_C}
    a0 = c[species[0]] * h
    a1 = c[species[1]] * h
    return [[a0 * ux, a0 * uy], [-a1 * ux, -a1 * uy]]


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
    if sorted(species) != ["A", "C"]:
        raise ValueError("claim covers the A-C pair only")
    pos = [[float(p["pos"][0]), float(p["pos"][1])] for p in parts]
    vel = [[float(p["vel"][0]), float(p["vel"][1])] for p in parts]
    r0 = math.dist(pos[0], pos[1])
    if not (DOM_LO - 1e-3 <= r0 <= DOM_HI + 1e-3):
        raise ValueError("initial separation outside [1.5, 7.0] (got %.3f)" % r0)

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
