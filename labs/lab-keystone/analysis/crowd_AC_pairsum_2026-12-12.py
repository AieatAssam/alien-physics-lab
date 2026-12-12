"""Pre-registered predictor (lab-keystone, round 3): P-0048 A-C pair law summed pairwise over N = 3 particles of species A and C.

Pair force on i from j: f = q_i q_j K(r) / r^2.5, acceleration of i = f * u_ij / m_i with u_ij = (x_j - x_i)/r (as in P-0044/P-0048).
q = {A: 1.0, C: -0.5}, m = {A: 1.0, C: 0.42}; K table identical to P-0048 (piecewise linear, clamped at both ends).
Specular walls at 0 and L = 10. RK4, internal step 0.002. Imports only math (python3 -I).

Usage: python3 -I crowd_AC_pairsum_2026-12-12.py  -> writes prereg_crowd_AC_2026-12-12.json (predictions and file hash), before results arrive.
"""
import hashlib, json, math, os

L = 10.0
P = 2.5
R_TAB = (5.0, 6.0, 7.0, 8.0, 9.0)
K_TAB = (17.834, 16.617, 15.121, 13.432, 11.624)
Q = {"A": 1.0, "C": -0.5}
M = {"A": 1.0, "C": 0.42}
H = 0.002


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
            f = Q[species[i]] * Q[species[j]] * _k(r) / r ** P
            ux, uy = dx / r, dy / r
            a[i][0] += f * ux / M[species[i]]
            a[i][1] += f * uy / M[species[i]]
            a[j][0] -= f * ux / M[species[j]]
            a[j][1] -= f * uy / M[species[j]]
    return a


def _step(pos, vel, species, h):
    n = len(pos)

    def sh(p, v, s):
        return [[p[i][k] + s * v[i][k] for k in range(2)] for i in range(n)]

    k1p, k1v = vel, _accel(pos, species)
    k2p, k2v = sh(vel, k1v, h / 2), _accel(sh(pos, k1p, h / 2), species)
    k3p, k3v = sh(vel, k2v, h / 2), _accel(sh(pos, k2p, h / 2), species)
    k4p, k4v = sh(vel, k3v, h), _accel(sh(pos, k3p, h), species)
    npos, nvel = [], []
    for i in range(n):
        pp, vv = [0.0, 0.0], [0.0, 0.0]
        for k in range(2):
            pp[k] = pos[i][k] + h / 6 * (k1p[i][k] + 2 * k2p[i][k] + 2 * k3p[i][k] + k4p[i][k])
            vv[k] = vel[i][k] + h / 6 * (k1v[i][k] + 2 * k2v[i][k] + 2 * k3v[i][k] + k4v[i][k])
            if pp[k] < 0.0:
                pp[k], vv[k] = -pp[k], -vv[k]
            elif pp[k] > L:
                pp[k], vv[k] = 2 * L - pp[k], -vv[k]
        npos.append(pp)
        nvel.append(vv)
    return npos, nvel


def predict_traj(pos, vel, species, duration, dt):
    """Return list of (t, positions) at t = 0, dt, ..., duration."""
    n_samp = int(round(duration / dt))
    out = []
    t = 0.0
    for i in range(n_samp + 1):
        target = round(i * dt, 9)
        while t < target - 1e-12:
            h = min(H, target - t)
            pos, vel = _step(pos, vel, species, h)
            t += h
        t = target
        out.append((target, [list(p) for p in pos]))
    return out


# The four requests of this round (all research account, N = 3, species A/C, T = 30, sample_dt 0.05).
SETUPS = {
    "001": [("A", [2.0, 2.0], [0.3, 0.1]), ("C", [7.5, 2.0], [-0.2, 0.0]), ("C", [4.75, 6.763], [0.0, -0.25])],
    "002": [("A", [2.0, 2.0], [0.2, 0.3]), ("A", [7.5, 2.0], [-0.3, 0.1]), ("C", [4.75, 6.763], [0.1, -0.2])],
    "003": [("A", [1.5, 5.0], [0.0, -0.3]), ("C", [5.8, 5.0], [0.25, 0.0]), ("C", [1.5, 9.2], [-0.3, 0.1])],
    "004": [("A", [2.0, 2.0], [0.5, 0.0]), ("C", [8.0, 2.0], [-0.4, 0.3]), ("C", [5.0, 7.196], [0.1, -0.5])],
    "005": [("A", [3.0, 3.0], [0.25, 0.15]), ("C", [7.5, 3.0], [-0.2, 0.2]), ("A", [5.25, 6.897], [0.0, -0.3])],
}

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    src = open(os.path.abspath(__file__), "rb").read()
    rec = {"predictor": os.path.basename(__file__), "sha256": hashlib.sha256(src).hexdigest(),
           "claim_domain": {"species": ["A", "C"], "r_range": [4.0, 7.0], "max_particles": 3},
           "predicted_error": 0.03, "falsifier": "per run, RMSE/L over t<=30 above 0.09 (3 x 0.03) for 4 or more of 5 runs => not supported; <=0.03 for at least 3 runs => supported at this error",
           "runs": {}}
    for k, parts in SETUPS.items():
        sp = [p[0] for p in parts]
        pos = [p[1] for p in parts]
        vel = [p[2] for p in parts]
        d = [math.dist(pos[i], pos[j]) for i in range(3) for j in range(i + 1, 3)]
        traj = predict_traj(pos, vel, sp, 30.0, 0.05)
        keep = {}
        for t, P_ in traj:
            if round(t, 6) in (5.0, 10.0, 20.0, 30.0):
                keep[str(t)] = P_
        rec["runs"]["2026-12-12/r3/lab-keystone/" + k] = {"species": "".join(sp), "pair_seps": [round(x, 4) for x in d],
                                                          "pred_positions": keep}
        print(k, ''.join(sp), 'seps', ['%.2f' % x for x in d])
    json.dump(rec, open(os.path.join(here, "prereg_crowd_AC_2026-12-12.json"), "w"), indent=1)
    print("wrote prereg, sha256", rec["sha256"][:16])
