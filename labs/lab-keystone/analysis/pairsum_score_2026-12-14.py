"""Pair-sum charge-mass predictor (P-0036 table, P-0049 charges/masses) for N particles, and scorer.

Law: a_i += q_i q_j K(r) / (r^2.5 m_i) * u_ij, with u_ij = (x_j - x_i)/r; equal and opposite on j.
K: P-0036 table, linear interp, clamped at both ends. Specular walls at 0 and L = 10. RK4, step H.
Charges/masses: A (1.0, 1.00), B (0.5, 0.72), C (-0.5, 0.42). Pure python (no numpy in sandbox); run with python3 -I.

Scores: RMSE/L over particles and coordinates at each sample time, reported at checkpoints and as the
first time above 0.02 and above 0.03.
"""
import json, math, os, sys

ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
L = 10.0
P = 2.5
R_TAB = (5.0, 6.0, 7.0, 8.0, 9.0)
K_TAB = (17.834, 16.617, 15.121, 13.432, 11.624)
Q = {'A': 1.0, 'B': 0.5, 'C': -0.5}
M = {'A': 1.0, 'B': 0.72, 'C': 0.42}
H = 0.002


def K(r):
    if r <= R_TAB[0]:
        return K_TAB[0]
    if r >= R_TAB[-1]:
        return K_TAB[-1]
    for i in range(len(R_TAB) - 1):
        if R_TAB[i] <= r <= R_TAB[i + 1]:
            t = (r - R_TAB[i]) / (R_TAB[i + 1] - R_TAB[i])
            return K_TAB[i] + t * (K_TAB[i + 1] - K_TAB[i])
    return K_TAB[-1]


def accel(pos, species):
    n = len(pos)
    acc = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = pos[j][0] - pos[i][0]
            dy = pos[j][1] - pos[i][1]
            r = math.hypot(dx, dy)
            f = Q[species[i]] * Q[species[j]] * K(r) / r ** P
            ux, uy = dx / r, dy / r
            acc[i][0] += f * ux / M[species[i]]
            acc[i][1] += f * uy / M[species[i]]
            acc[j][0] -= f * ux / M[species[j]]
            acc[j][1] -= f * uy / M[species[j]]
    return acc


def step(pos, vel, species, h):
    n = len(pos)

    def sh(p, v, s):
        return [[p[i][k] + s * v[i][k] for k in range(2)] for i in range(n)]

    k1p, k1v = vel, accel(pos, species)
    p2, v2 = sh(pos, k1p, h / 2), sh(vel, k1v, h / 2)
    k2p, k2v = v2, accel(p2, species)
    p3, v3 = sh(pos, k2p, h / 2), sh(vel, k2v, h / 2)
    k3p, k3v = v3, accel(p3, species)
    p4, v4 = sh(pos, k3p, h), sh(vel, k3v, h)
    k4p, k4v = v4, accel(p4, species)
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


def predict_track(particles, duration, sample_dt):
    """Return dict t -> list of [x, y] for each particle index, sampled at multiples of sample_dt."""
    species = [p['species'] for p in particles]
    pos = [[float(p['pos'][0]), float(p['pos'][1])] for p in particles]
    vel = [[float(p['vel'][0]), float(p['vel'][1])] for p in particles]
    n_samp = int(round(duration / sample_dt))
    out = {}
    t = 0.0
    for i in range(n_samp + 1):
        target = round(i * sample_dt, 9)
        while t < target - 1e-12:
            h = min(H, target - t)
            pos, vel = step(pos, vel, species, h)
            t += h
        t = target
        out[round(target, 6)] = [list(p) for p in pos]
    return out


def score_run(rid):
    day, rnd, lab, n = rid.split('/')
    res = json.load(open(os.path.join(ROOT, 'results', day, rnd, lab, n + '.json')))
    req = json.load(open(os.path.join(ROOT, 'requests', day, rnd, lab, n + '.json')))
    setup = req['setup']
    parts = setup['particles']
    species = [p['species'] for p in parts]
    pred = predict_track(parts, setup['duration'], setup['sample_dt'])
    rows = []
    for s in res['samples']:
        tk = round(s['t'], 6)
        if tk not in pred:
            continue
        sq, c = 0.0, 0
        for p in s['particles']:
            q = pred[tk][p['id']]
            sq += (p['pos'][0] - q[0]) ** 2 + (p['pos'][1] - q[1]) ** 2
            c += 2
        rows.append((tk, math.sqrt(sq / c) / L))
    first = {}
    for thr in (0.02, 0.03):
        first[thr] = next((t for t, e in rows if e > thr), None)
    ck = {}
    for tc in (2.0, 5.0, 10.0, 20.0, 30.0):
        m = [e for t, e in rows if abs(t - tc) < 1e-6]
        if m:
            ck[tc] = m[0]
    full = max(e for _, e in rows)
    return {'rid': rid, 'species': ''.join(species), 'n': len(parts), 'duration': setup['duration'],
            'checkpoints': ck, 'max': full, 'first_gt_0.02': first[0.02], 'first_gt_0.03': first[0.03],
            'events': len(res['events']), 'status': res['status']}


if __name__ == '__main__':
    for rid in sys.argv[1:]:
        r = score_run(rid)
        print(json.dumps(r))
