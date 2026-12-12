"""Score 2026-12-12 research runs against the P-0044 predictor (pre-registered for 001).
RMSE/L over particles, coords, samples with t <= tmax. Pure python; run with python3 -I."""
import importlib.util, json, math, sys
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
L = 10.0

def load(pid):
    spec = importlib.util.spec_from_file_location('m_' + pid.replace('-', '_'), '%s/papers/%s/model.py' % (ROOT, pid))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def paths(rid):
    day, rnd, lab, n = rid.split('/')
    return ('%s/requests/%s/%s/%s/%s.json' % (ROOT, day, rnd, lab, n),
            '%s/results/%s/%s/%s/%s.json' % (ROOT, day, rnd, lab, n))

def errs(model, rid):
    rq, rs = paths(rid)
    req = json.load(open(rq)); res = json.load(open(rs))
    pred = model.predict(req['setup'])
    pm = {round(s['t'], 9): s for s in pred}
    out = []  # (t, sq, cnt)
    for s in res['samples']:
        t = round(s['t'], 9)
        if t not in pm: continue
        mp = {p['id']: p['pos'] for p in pm[t]['particles']}
        sq = 0.0; c = 0
        for p in s['particles']:
            q = mp[p['id']]
            sq += (p['pos'][0] - q[0]) ** 2 + (p['pos'][1] - q[1]) ** 2; c += 2
        out.append((t, sq, c))
    return out, len(res['events'])

def rmse_upto(out, tmax):
    sq = sum(o[1] for o in out if o[0] <= tmax + 1e-9); c = sum(o[2] for o in out if o[0] <= tmax + 1e-9)
    return math.sqrt(sq / c) / L if c else float('nan')

if __name__ == '__main__':
    pid = sys.argv[1]
    m = load(pid)
    for rid in sys.argv[2:]:
        out, ev = errs(m, rid)
        print('%s %s events=%d  err(t<=5)=%.5f  err(t<=10)=%.5f  err(all)=%.5f' % (
            pid, rid, ev, rmse_upto(out, 5), rmse_upto(out, 10), rmse_upto(out, 1e9)))
        # per-time error at a few checkpoints
        for tc in (1, 2, 3, 5, 7, 10):
            near = [o for o in out if abs(o[0] - tc) < 1e-6]
            if near:
                print('   t=%g  e=%.5f' % (tc, math.sqrt(near[0][1] / near[0][2]) / L))
