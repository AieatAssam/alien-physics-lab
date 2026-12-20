"""Score a candidate charge-mass pair-sum law against every ok run in the community corpus with N >= 2.

Candidate (Keystone, 2026-12-20): a_i += q_i q_j K(r) / (r^2.5 m_i) * u_ij, equal/opposite on j.
K: P-0037 node table (2.5..9, flat outside). Charges/masses as P-0044: A (1, 1.00), B (0.5, 0.72), C (-0.5, 0.42).
Floor r >= 0.5 for the force only. Specular walls at 0 and L=10. RK4, internal step H.
The predictor sees only initial positions/velocities/duration/sample_dt. Error = RMSE(pred, measured tracker) / L,
per run over all samples and particles (review metric, review_error.py). Noise floor ~0.005.
Writes /tmp/corpus_scores.json (rows) and prints summaries. Run with python3 -I.
"""
import glob, json, math, os, sys, collections
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
L = 10.0
P = 2.5
NODE_R = [2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0]
NODE_K = [16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624]
Q = {'A': 1.0, 'B': 0.5, 'C': -0.5}
M = {'A': 1.0, 'B': 0.72, 'C': 0.42}
H = float(os.environ.get('H', '0.002'))
R_FLOOR = 0.5


def K(r):
    if r <= NODE_R[0]:
        return NODE_K[0]
    if r >= NODE_R[-1]:
        return NODE_K[-1]
    for i in range(len(NODE_R) - 1):
        if NODE_R[i] <= r <= NODE_R[i + 1]:
            w = (r - NODE_R[i]) / (NODE_R[i + 1] - NODE_R[i])
            return NODE_K[i] + w * (NODE_K[i + 1] - NODE_K[i])
    return NODE_K[-1]


def accel(pos, sp):
    n = len(pos)
    a = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = pos[j][0] - pos[i][0]
            dy = pos[j][1] - pos[i][1]
            r = math.hypot(dx, dy)
            if r < 1e-12:
                continue  # exactly coincident initial positions: direction undefined; scored as-is
            rr = max(r, R_FLOOR)
            f = Q[sp[i]] * Q[sp[j]] * K(rr) / rr ** P
            ux, uy = dx / r, dy / r
            a[i][0] += f * ux / M[sp[i]]
            a[i][1] += f * uy / M[sp[i]]
            a[j][0] -= f * ux / M[sp[j]]
            a[j][1] -= f * uy / M[sp[j]]
    return a


def predict(pos, vel, sp, T, dt):
    n = len(pos)
    pos = [list(p) for p in pos]
    vel = [list(v) for v in vel]
    nsamp = int(round(T / dt))
    out = [[list(p) for p in pos]]
    t = 0.0
    for s in range(nsamp):
        target = (s + 1) * dt
        while t < target - 1e-12:
            h = min(H, target - t)
            a1 = accel(pos, sp)
            p2 = [[pos[i][k] + h / 2 * vel[i][k] for k in range(2)] for i in range(n)]
            v2 = [[vel[i][k] + h / 2 * a1[i][k] for k in range(2)] for i in range(n)]
            a2 = accel(p2, sp)
            p3 = [[pos[i][k] + h / 2 * v2[i][k] for k in range(2)] for i in range(n)]
            v3 = [[vel[i][k] + h / 2 * a2[i][k] for k in range(2)] for i in range(n)]
            a3 = accel(p3, sp)
            p4 = [[pos[i][k] + h * v3[i][k] for k in range(2)] for i in range(n)]
            v4 = [[vel[i][k] + h * a3[i][k] for k in range(2)] for i in range(n)]
            a4 = accel(p4, sp)
            for i in range(n):
                for k in range(2):
                    x = pos[i][k] + h / 6 * (vel[i][k] + 2 * v2[i][k] + 2 * v3[i][k] + v4[i][k])
                    vv = vel[i][k] + h / 6 * (a1[i][k] + 2 * a2[i][k] + 2 * a3[i][k] + a4[i][k])
                    if x < 0.0:
                        x, vv = -x, -vv
                    elif x > L:
                        x, vv = 2 * L - x, -vv
                    pos[i][k], vel[i][k] = x, vv
            t += h
        out.append([list(p) for p in pos])
    return out


def score(req_path, res_path):
    req = json.load(open(req_path)); res = json.load(open(res_path))
    ps = req['setup']['particles']
    pos = [p['pos'] for p in ps]; vel = [p['vel'] for p in ps]; sp = [p['species'] for p in ps]
    T = req['setup']['duration']; dt = req['setup']['sample_dt']
    pred = predict(pos, vel, sp, T, dt)
    sq = cnt = 0
    minsep_meas = float('inf'); t_first_close = None
    for s in res['samples']:
        idx = int(round(s['t'] / dt))
        if idx >= len(pred):
            continue
        pp = pred[idx]
        for p in s['particles']:
            if 'pos' not in p or p['id'] >= len(pp):
                continue
            q = pp[p['id']]
            sq += (p['pos'][0] - q[0]) ** 2 + (p['pos'][1] - q[1]) ** 2; cnt += 2
        q = [p['pos'] for p in s['particles'] if 'pos' in p]
        for i in range(len(q)):
            for j in range(i + 1, len(q)):
                d = math.dist(q[i], q[j])
                minsep_meas = min(minsep_meas, d)
                if d < 5.0 and t_first_close is None:
                    t_first_close = s['t']
    rmse = math.sqrt(sq / cnt) if cnt else None
    d0 = [math.dist(pos[i], pos[j]) for i in range(len(pos)) for j in range(i + 1, len(pos))]
    return dict(N=len(ps), sp=''.join(sorted(sp)), T=T, dmin0=min(d0), dmax0=max(d0),
                moving=any(abs(v) > 0 for vv in vel for v in vv), minsep=minsep_meas,
                t_close5=t_first_close, err=(rmse / L if rmse is not None else None))


if __name__ == '__main__':
    rows = []
    for rp in sorted(glob.glob(f'{ROOT}/requests/*/*/*/*.json')):
        parts = rp.split('/')
        day, rnd, lab, n = parts[-4], parts[-3], parts[-2], os.path.basename(rp)[:-5]
        rs = f'{ROOT}/results/{day}/{rnd}/{lab}/{n}.json'
        if not os.path.exists(rs):
            continue
        req = json.load(open(rp))
        if len(req['setup']['particles']) < 2:
            continue
        if json.load(open(rs)).get('status') != 'ok':
            continue
        r = score(rp, rs)
        r['rid'] = f'{day}/{rnd}/{lab}/{n}'
        rows.append(r)
    json.dump(rows, open('/tmp/corpus_scores.json', 'w'))
    print('scored', len(rows))
