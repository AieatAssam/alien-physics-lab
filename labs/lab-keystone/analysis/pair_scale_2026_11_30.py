"""Scale fits for a two-body pair law on the P-0037 node table, same integrator for A-A and B-B.

Law: each particle accelerates toward the other with magnitude m * K(r) / r^2.5, K = P-0037 piecewise-linear table
(flat outside [2.5, 9]). m = s for A-A (s = 1 means the P-0037 table exactly), m = rho for B-B (P-0038 uses rho = 0.3505).
Equal masses, centroid fixed at the initial midpoint. Relative coordinate integrated with RK4, step 0.0005 (matches
sample_dt 0.0005). No walls and no contact guard here: fits are made only on runs whose min separation stays above 2.0
(reported). Tracker noise sigma 0.05 per coordinate. chi2 over x, y of all samples with t > 0.

Usage (module): fit(request_path, result_path, grid) -> dict(m_hat, sigma, chi2_per_dof, min_sep)
"""
import json
import math

NODE_R = [2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0]
NODE_K = [16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624]
P = 2.5
H = 0.0005
SIGMA = 0.05


def K(r):
    if r <= NODE_R[0]:
        return NODE_K[0]
    if r >= NODE_R[-1]:
        return NODE_K[-1]
    for k in range(len(NODE_R) - 1):
        if NODE_R[k] <= r <= NODE_R[k + 1]:
            w = (r - NODE_R[k]) / (NODE_R[k + 1] - NODE_R[k])
            return NODE_K[k] + w * (NODE_K[k + 1] - NODE_K[k])
    raise ValueError


def trajectory(m, rvec0, n_steps):
    """Relative vector d = p1 - p0 integrated from rest; returns list of d at t = k*H for k = 0..n_steps."""
    def acc(d):
        r = math.hypot(d[0], d[1])
        g = -2.0 * m * K(r) / r ** (P + 1.0)  # relative acceleration, toward the other particle
        return [g * d[0], g * d[1]]
    d = list(rvec0)
    v = [0.0, 0.0]
    out = [list(d)]
    h = H
    for _ in range(n_steps):
        a1 = acc(d)
        d2 = [d[i] + h / 2 * v[i] for i in range(2)]
        v2 = [v[i] + h / 2 * a1[i] for i in range(2)]
        a2 = acc(d2)
        d3 = [d[i] + h / 2 * v2[i] for i in range(2)]
        v3 = [v[i] + h / 2 * a2[i] for i in range(2)]
        a3 = acc(d3)
        d4 = [d[i] + h * v3[i] for i in range(2)]
        v4 = [v[i] + h * a3[i] for i in range(2)]
        a4 = acc(d4)
        d = [d[i] + h / 6 * (v[i] + 2 * v2[i] + 2 * v3[i] + v4[i]) for i in range(2)]
        v = [v[i] + h / 6 * (a1[i] + 2 * a2[i] + 2 * a3[i] + a4[i]) for i in range(2)]
        out.append(list(d))
    return out


def chi2_for(m, req, res):
    ps = req['setup']['particles']
    p0 = ps[0]['pos']; p1 = ps[1]['pos']
    cx = [(p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2]
    rvec0 = [p1[0] - p0[0], p1[1] - p0[1]]
    samples = [s for s in res['samples'] if s['t'] > 0]
    n_steps = int(round(max(s['t'] for s in samples) / H))
    traj = trajectory(m, rvec0, n_steps)
    min_sep = min(math.hypot(d[0], d[1]) for d in traj)
    c = 0.0; n = 0
    for s in samples:
        k = int(round(s['t'] / H))
        d = traj[k]
        pred = [[cx[0] - d[0] / 2, cx[1] - d[1] / 2], [cx[0] + d[0] / 2, cx[1] + d[1] / 2]]
        for p in s['particles']:
            q = pred[p['id']]
            c += ((p['pos'][0] - q[0]) ** 2 + (p['pos'][1] - q[1]) ** 2) / SIGMA ** 2
            n += 2
    return c, n, min_sep


def fit(req_path, res_path, grid):
    req = json.load(open(req_path)); res = json.load(open(res_path))
    vals = []; n = 0; mins = []
    for m in grid:
        c, n, ms = chi2_for(m, req, res)
        vals.append(c); mins.append(ms)
    i = min(range(len(vals)), key=lambda j: vals[j])
    if i == 0 or i == len(vals) - 1:
        return {'m_hat': None, 'sigma': None, 'chi2_per_dof': None, 'min_sep': min(mins)}
    y0, y1, y2 = vals[i - 1], vals[i], vals[i + 1]
    h = grid[1] - grid[0]
    denom = y0 - 2 * y1 + y2
    off = 0.5 * (y0 - y2) / denom
    m_hat = grid[i] + off * h
    curv = denom / h ** 2
    sigma = math.sqrt(2.0 / curv)
    return {'m_hat': m_hat, 'sigma': sigma, 'chi2_per_dof': vals[i] / (n - 1), 'min_sep': min(mins)}


if __name__ == '__main__':
    import sys
    ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
    lo, hi, step = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
    n = int(round((hi - lo) / step)) + 1
    grid = [round(lo + step * i, 6) for i in range(n)]
    for rid in sys.argv[4:]:
        day, rnd, lab, k = rid.split('/')
        req = '%s/requests/%s/%s/%s/%s.json' % (ROOT, day, rnd, lab, k)
        res = '%s/results/%s/%s/%s/%s.json' % (ROOT, day, rnd, lab, k)
        r = fit(req, res, grid)
        print(rid, 'm_hat=%s sigma=%s chi2/dof=%s min_sep=%.3f' % (
            None if r['m_hat'] is None else '%.4f' % r['m_hat'],
            None if r['sigma'] is None else '%.4f' % r['sigma'],
            None if r['chi2_per_dof'] is None else '%.2f' % r['chi2_per_dof'],
            r['min_sep']))
