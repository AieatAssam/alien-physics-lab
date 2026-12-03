"""B-B tail check (research 2026-12-01/r3/lab-keystone/005, 006): flat K beyond 9 (P-0040 table) vs linear continuation
of the last segment. Each model is scored at rho = 0.3505 and with rho fitted on a grid, on the mean separation and on
the judged RMSE/L. Usage: python3 -I tail_check_2026_12_03.py
"""
import importlib.util, json, math
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
spec = importlib.util.spec_from_file_location('p0040', ROOT + '/papers/P-0040/model.py')
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
K_flat = M.K
def K_lin(r):
    if r <= 9.0:
        return K_flat(r)
    return M.NODE_K[-1] + (M.NODE_K[-1] - M.NODE_K[-2]) / (M.NODE_R[-1] - M.NODE_R[-2]) * (r - 9.0)
def run(setup, rho, Kfun):
    M.K = Kfun; M.RHO = rho
    x = [list(map(float, p['pos'])) for p in setup['particles']]; v = [[0.0, 0.0] for _ in x]
    dt = float(setup['sample_dt']); n = int(round(float(setup['duration']) / dt))
    out = [x]
    for _ in range(n):
        x, v = M._step(x, v, dt)
        out.append(x)
    M.K = K_flat
    return out
def score(rid_n):
    req = json.load(open('%s/requests/2026-12-01/r3/lab-keystone/%s.json' % (ROOT, rid_n)))
    res = json.load(open('%s/results/2026-12-01/r3/lab-keystone/%s.json' % (ROOT, rid_n)))
    data = [[(p['pos'][0], p['pos'][1]) for p in smp['particles']] for smp in res['samples']]
    print(rid_n, 'r0 =', round(math.dist(req['setup']['particles'][0]['pos'], req['setup']['particles'][1]['pos']), 3), 'T =', req['setup']['duration'])
    for name, Kf in [('flat', K_flat), ('linear', K_lin)]:
        best = None
        for rho in [0.3440 + 0.0005 * i for i in range(0, 25)]:
            tr = run(req['setup'], rho, Kf)
            sq = 0.0; cnt = 0
            for k in range(len(data)):
                for i in range(2):
                    sq += (data[k][i][0] - tr[k][i][0]) ** 2 + (data[k][i][1] - tr[k][i][1]) ** 2; cnt += 2
            rm = math.sqrt(sq / cnt)
            if best is None or rm < best[1]:
                best = (rho, rm)
        tr = run(req['setup'], 0.3505, Kf)
        sq = sum((data[k][i][0]-tr[k][i][0])**2 + (data[k][i][1]-tr[k][i][1])**2 for k in range(len(data)) for i in range(2))
        end_sep = math.dist(tr[-1][0], tr[-1][1])
        print('  %-7s rho=0.3505: RMSE/L %.5f  end sep %.3f | best rho %.4f RMSE/L %.5f' % (name, math.sqrt(sq / (2*len(data)*2)) / 10, end_sep, best[0], best[1] / 10))
    d_end = [math.dist(data[-1][0], data[-1][1])]
    print('  measured end sep (single sample) %.3f' % d_end[0])
if __name__ == '__main__':
    for n in ['005', '006']:
        score(n)
