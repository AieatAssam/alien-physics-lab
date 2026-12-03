"""Global rho fit for a pure B-B pair sum (P-0037 / P-0040 node table), any N, any layout.
Uses the P-0040 integrator and K table (module imported from papers/P-0040/model.py; predict() is NOT used,
so layouts outside the claim's domain can still be scored). Usage: python3 -I fit_rho_pairsum_2026_12_03.py <request_id> [...]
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
    v = [[0.0, 0.0] for _ in x]
    dt = float(setup['sample_dt']); dur = float(setup['duration'])
    nsamp = int(round(dur / dt))
    h = dt  # dt <= 0.005 in all runs here; one RK4 step per sample interval
    out = [x]; mind = 1e9
    for _ in range(nsamp):
        x, v = M._step(x, v, h)
        for i in range(len(x)):
            for j in range(i + 1, len(x)):
                mind = min(mind, math.dist(x[i], x[j]))
        out.append(x)
    return out, mind

def sse(res, traj, dt):
    s = 0.0; n = 0; per_t = []
    for k, smp in enumerate(res['samples']):
        if k >= len(traj): break
        for p in smp['particles']:
            if 'pos' not in p: continue
            q = traj[k][p['id']]
            s += (p['pos'][0] - q[0]) ** 2 + (p['pos'][1] - q[1]) ** 2; n += 2
    return s, n

def fit(rid):
    req, res = load(rid)
    setup = req['setup']
    grid = [0.3440 + 0.0005 * i for i in range(0, 25)]  # 0.3440 .. 0.3560
    best = None; table = []
    for rho in grid:
        traj, mind = sim(setup, rho)
        s, n = sse(res, traj, setup['sample_dt'])
        table.append((rho, s, n, mind))
    rho0, s0, n0, mind0 = min(table, key=lambda r: r[1])
    s2 = s0 / n0
    # parabola curvature around the minimum on the chi2 = s/s2 scale
    i0 = [r[0] for r in table].index(rho0)
    pts = table[max(0, i0 - 3):i0 + 4]
    # least-squares quadratic chi2(rho) = A + B(rho-rho0) + C(rho-rho0)^2 over 7 nearest grid points
    xs = [r[0] - rho0 for r in pts]; ys = [r[1] / s2 for r in pts]
    S = lambda f: sum(f(x) for x in xs)
    import itertools
    # normal equations for [1, x, x^2]
    m = [[S(lambda x: 1), S(lambda x: x), S(lambda x: x*x)], [S(lambda x: x), S(lambda x: x*x), S(lambda x: x**3)], [S(lambda x: x*x), S(lambda x: x**3), S(lambda x: x**4)]]
    r_ = [sum(y for y in ys), sum(x*y for x, y in zip(xs, ys)), sum(x*x*y for x, y in zip(xs, ys))]
    # solve 3x3 by Cramer
    def det3(a): return a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0])
    D = det3(m)
    C = det3([[m[i][0], m[i][1], r_[i]] for i in range(3)]) / D
    curv = 2 * C  # d2chi2/drho2
    sig = math.sqrt(2.0 / curv)
    traj, mind = sim(setup, rho0)
    null_traj, _ = sim(setup, 0.0)
    s_null, _ = sse(res, null_traj, setup['sample_dt'])
    s_350, _ = sse(res, sim(setup, 0.3505)[0], setup['sample_dt'])
    N = len(setup['particles'])
    dmax = max(math.dist(setup['particles'][i]['pos'], setup['particles'][j]['pos']) for i in range(N) for j in range(i+1, N))
    dmin = min(math.dist(setup['particles'][i]['pos'], setup['particles'][j]['pos']) for i in range(N) for j in range(i+1, N))
    # time-binned residual RMS (4 bins)
    nS = len(res['samples']); bins = [[] for _ in range(4)]
    for k, smp in enumerate(res['samples']):
        if k >= len(traj): break
        q = 0.0; c = 0
        for p in smp['particles']:
            if 'pos' not in p: continue
            qq = traj[k][p['id']]; q += (p['pos'][0]-qq[0])**2 + (p['pos'][1]-qq[1])**2; c += 2
        if c: bins[min(3, k * 4 // nS)].append(q / c)
    binrms = [round(math.sqrt(sum(b) / len(b)), 4) for b in bins if b]
    rmse_best = math.sqrt(s0 / n0) / 10.0
    rmse_350 = math.sqrt(s_350 / n0) / 10.0
    rmse_null = math.sqrt(s_null / n0) / 10.0
    print('%s N=%d sep=[%.3f,%.3f] T=%.2f dt=%g' % (rid, N, dmin, dmax, setup['duration'], setup['sample_dt']))
    print('  rho_fit=%.5f sigma_stat=%.5f dev_from_0.3505=%.2f sigma  residRMS=%.4f  min_pair_sep(at fit)=%.3f' %
          (rho0, sig, (rho0 - 0.3505) / sig, math.sqrt(s2), mind))
    print('  judged RMSE/L: at fit=%.5f  at 0.3505=%.5f  zero-force null=%.5f' % (rmse_best, rmse_350, rmse_null))
    print('  time-binned residual RMS (4 bins): %s' % binrms)

if __name__ == '__main__':
    for rid in sys.argv[1:]:
        fit(rid)
