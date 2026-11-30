"""Per-run scale fit of P-0038's rho (B-B constant) against tracker samples.
Usage: python3 -I bb_rho_scan_2026-11-30.py <model.py> <request paths...>
Model is loaded from the given file; RHO is overwritten per grid point. chi2 over x,y of all samples, sigma = 0.05.
Reports the grid minimum and a parabola-based estimate with 1-sigma from delta chi2 = 1.
"""
import importlib.util, json, math, sys
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
SIGMA = 0.05

def load(path):
    spec = importlib.util.spec_from_file_location('mdl', path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def chi2_at(m, req, res, rho):
    m.RHO = rho
    pred = m.predict(req['setup'])
    pmap = {round(s['t'], 9): s for s in pred}
    c = 0.0; n = 0
    for s in res['samples']:
        t = round(s['t'], 9)
        if t == 0.0 or t not in pmap:
            continue
        mp = {p['id']: p['pos'] for p in pmap[t]['particles']}
        for p in s['particles']:
            q = mp[p['id']]
            c += ((p['pos'][0] - q[0]) ** 2 + (p['pos'][1] - q[1]) ** 2) / SIGMA ** 2
            n += 2
    return c, n

if __name__ == '__main__':
    m = load(sys.argv[1])
    for rid in sys.argv[2:]:
        day, rnd, lab, k = rid.split('/')
        req = json.load(open('%s/requests/%s/%s/%s/%s.json' % (ROOT, day, rnd, lab, k)))
        res = json.load(open('%s/results/%s/%s/%s/%s.json' % (ROOT, day, rnd, lab, k)))
        grid = [0.3300 + 0.0005 * i for i in range(121)]  # 0.33 .. 0.39
        vals = []
        n = 0
        for g in grid:
            c, n = chi2_at(m, req, res, g)
            vals.append(c)
        i = min(range(len(vals)), key=lambda j: vals[j])
        i = max(1, min(len(vals) - 2, i))
        # parabola through three points around the minimum
        y0, y1, y2 = vals[i - 1], vals[i], vals[i + 1]
        h = grid[1] - grid[0]
        denom = (y0 - 2 * y1 + y2)
        off = 0.5 * (y0 - y2) / denom if denom else 0.0
        rho_hat = grid[i] + off * h
        curv = denom / h ** 2  # chi2 = curv/2 * (rho-rho_hat)^2 + const
        sig = math.sqrt(2.0 / curv) if curv > 0 else float('nan')
        print('%s n=%d rho_hat=%.4f +/- %.4f chi2/dof=%.2f' % (rid, n, rho_hat, sig, min(vals) / (n - 1)))
