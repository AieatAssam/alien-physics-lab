"""Velocity-aware scale fit for round-3 (2026-12-05) moving runs. Lab-keystone.

Pre-registered in labs/lab-keystone/analysis/prereg_2026-12-05_round3_moving.json (decision rule: fitted rho within
2 sigma of 0.3505 and residual RMS near tracker noise 0.05 => velocity-independent for B).

Uses the P-0040 integrator (K table and _step) with the request's INITIAL VELOCITIES (the older fit script sets v = 0).
One scale RHO multiplies the whole pair table. Pure python (numpy not installed). Run with:
    python3 -I fit_rho_velocity_2026_12_06.py <request_id> [...]
"""
import importlib.util, json, math, sys

ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
spec = importlib.util.spec_from_file_location('p0040', ROOT + '/papers/P-0040/model.py')
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)


def load(rid):
    day, rnd, lab, n = rid.split('/')
    req = json.load(open('%s/requests/%s/%s/%s/%s.json' % (ROOT, day, rnd, lab, n)))
    res = json.load(open('%s/results/%s/%s/%s/%s.json' % (ROOT, day, rnd, lab, n)))
    return req, res


def sim(setup, rho):
    M.RHO = rho
    parts = setup['particles']
    x = [list(map(float, p['pos'])) for p in parts]
    v = [list(map(float, p['vel'])) for p in parts]
    dt = float(setup['sample_dt']); dur = float(setup['duration'])
    nsamp = int(round(dur / dt))
    out = [x]; mind = 1e9
    for _ in range(nsamp):
        x, v = M._step(x, v, dt)
        for i in range(len(x)):
            for j in range(i + 1, len(x)):
                mind = min(mind, math.dist(x[i], x[j]))
        out.append(x)
    return out, mind


def sse(res, traj):
    s = 0.0; n = 0
    for k, smp in enumerate(res['samples']):
        if k >= len(traj):
            break
        for p in smp['particles']:
            if 'pos' not in p:
                continue
            q = traj[k][p['id']]
            s += (p['pos'][0] - q[0]) ** 2 + (p['pos'][1] - q[1]) ** 2; n += 2
    return s, n


def fit(rid):
    req, res = load(rid)
    setup = req['setup']
    grid = [0.3440 + 0.0005 * i for i in range(0, 25)]
    table = []
    for rho in grid:
        traj, mind = sim(setup, rho)
        s, n = sse(res, traj)
        table.append((rho, s, n, mind))
    rho0, s0, n0, mind0 = min(table, key=lambda r: r[1])
    s2 = s0 / n0
    i0 = [r[0] for r in table].index(rho0)
    on_edge = i0 in (0, len(grid) - 1)
    pts = table[max(0, i0 - 3):i0 + 4]
    xs = [r[0] - rho0 for r in pts]; ys = [r[1] / s2 for r in pts]
    S = lambda f: sum(f(x) for x in xs)
    m = [[S(lambda x: 1), S(lambda x: x), S(lambda x: x * x)],
         [S(lambda x: x), S(lambda x: x * x), S(lambda x: x ** 3)],
         [S(lambda x: x * x), S(lambda x: x ** 3), S(lambda x: x ** 4)]]
    r_ = [sum(ys), sum(x * y for x, y in zip(xs, ys)), sum(x * x * y for x, y in zip(xs, ys))]

    def det3(a):
        return (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
                - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
                + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]))
    D = det3(m)
    C = det3([[m[i][0], m[i][1], r_[i]] for i in range(3)]) / D
    sig = math.sqrt(2.0 / (2 * C))
    traj, mind = sim(setup, rho0)
    s_null, _ = sse(res, sim(setup, 0.0)[0])
    s_350, _ = sse(res, sim(setup, 0.3505)[0])
    N = len(setup['particles'])
    pos0 = [p['pos'] for p in setup['particles']]
    dmax = max(math.dist(pos0[i], pos0[j]) for i in range(N) for j in range(i + 1, N))
    dmin = min(math.dist(pos0[i], pos0[j]) for i in range(N) for j in range(i + 1, N))
    nS = len(res['samples']); bins = [[] for _ in range(4)]
    for k, smp in enumerate(res['samples']):
        if k >= len(traj):
            break
        q = 0.0; c = 0
        for p in smp['particles']:
            if 'pos' not in p:
                continue
            qq = traj[k][p['id']]
            q += (p['pos'][0] - qq[0]) ** 2 + (p['pos'][1] - qq[1]) ** 2; c += 2
        if c:
            bins[min(3, k * 4 // nS)].append(q / c)
    binrms = [round(math.sqrt(sum(b) / len(b)), 4) for b in bins if b]
    print('%s N=%d r0=[%.3f,%.3f] T=%.2f dt=%g species=%s' % (
        rid, N, dmin, dmax, setup['duration'], setup['sample_dt'],
        ''.join(p['species'] for p in setup['particles'])))
    print('  rho_fit=%.5f sigma_stat=%.5f dev_from_0.3505=%.2f sigma edge=%s chi2/dof=%.2f' % (
        rho0, sig, (rho0 - 0.3505) / sig, on_edge, (s0 / n0) / 0.05 ** 2))
    print('  residRMS=%.4f (tracker sd 0.05)  min_pair_sep(at fit)=%.3f' % (math.sqrt(s2), mind))
    print('  judged RMSE/L: at fit=%.5f  at 0.3505=%.5f  zero-force=%.5f' % (
        math.sqrt(s0 / n0) / 10.0, math.sqrt(s_350 / n0) / 10.0, math.sqrt(s_null / n0) / 10.0))
    print('  time-binned residual RMS (4 bins): %s' % binrms)


if __name__ == '__main__':
    for rid in sys.argv[1:]:
        fit(rid)
