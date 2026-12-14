"""Score P-0049 (lab-c, Nullius) on our review-account runs, using the paper's own predict() unchanged.

Whole-run RMSE/L: sqrt(mean over samples, particles, coords of squared error) / L, L = 10.
Judge rules (from the round prompt): run must be in domain (species A/C, 2 particles, initial
separation in [4, 7]); replicated needs >= 3 cited in-domain runs with error <= 3 * 0.35 = 1.05;
falsified needs every cited in-domain run above 1.05.

Usage: python3 -I review_P0049_score_2026-12-14.py <day/round/lab/nnn> ...
Pure python. Imports P-0049 model.py by file path (it imports only math).
"""
import importlib.util, json, math, os, sys

ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
L = 10.0
PRED_ERR = 0.35

spec = importlib.util.spec_from_file_location('p0049', os.path.join(ROOT, 'papers/P-0049/model.py'))
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)


def in_domain(parts):
    if len(parts) != 2:
        return False, 'not 2 particles'
    if any(p['species'] not in ('A', 'C') for p in parts):
        return False, 'species outside A, C'
    r0 = math.dist(parts[0]['pos'], parts[1]['pos'])
    if not (4.0 - 1e-3 <= r0 <= 7.0 + 1e-3):
        return False, 'r0=%.3f outside [4,7]' % r0
    return True, 'ok r0=%.3f' % r0


def score(rid):
    day, rnd, lab, n = rid.split('/')
    base = os.path.join(ROOT, '%s', day, rnd, lab, n + '.json')
    res = json.load(open(base % 'results'))
    req = json.load(open(base % 'requests'))
    ok, why = in_domain(req['setup']['particles'])
    if not ok:
        return {'rid': rid, 'in_domain': False, 'why': why}
    pred = model.predict(req['setup'])
    by_t = {round(s['t'], 6): s for s in pred}
    sq, c, rows = 0.0, 0, []
    for s in res['samples']:
        tk = round(s['t'], 6)
        if tk not in by_t:
            continue
        e2, cc = 0.0, 0
        for p in s['particles']:
            q = by_t[tk]['particles'][p['id']]['pos']
            e2 += (p['pos'][0] - q[0]) ** 2 + (p['pos'][1] - q[1]) ** 2
            cc += 2
        sq += e2
        c += cc
        rows.append((tk, math.sqrt(e2 / cc) / L))
    rmse = math.sqrt(sq / c) / L
    rep = rmse <= 3 * PRED_ERR
    return {'rid': rid, 'in_domain': True, 'why': why, 'status': res['status'],
            'rmse_over_L': round(rmse, 4), 'within_3x_bound': rep,
            'max_err': round(max(e for _, e in rows), 4),
            'checkpoints': {tc: round(e, 4) for tc, e in rows if abs(tc - round(tc)) < 1e-9 and round(tc) in (5, 10, 20, 30)}}


if __name__ == '__main__':
    for rid in sys.argv[1:]:
        try:
            print(json.dumps(score(rid)))
        except FileNotFoundError as exc:
            print(json.dumps({'rid': rid, 'missing': str(exc)}))
