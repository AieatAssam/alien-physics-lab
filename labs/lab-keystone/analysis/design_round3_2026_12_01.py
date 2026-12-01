"""Round 3 (2026-12-01) design, lab-keystone.

Writes:
  out/requests/2026-12-01/r3/lab-keystone/001..004.json  review account, cites P-0040 (16 B at rest, T 1)
  out/requests/2026-12-01/r3/lab-keystone/005..006.json  research account, B-B pair on the diagonal at r0 10.5 and 12.5 (K tail test)
  out/requests/2026-12-01/r3/lab-keystone/007.json       grant account, main event: 16 B, 4x4, spacing 3.3, origin 0.05, T 1.5
Writes pre-registrations to out/labs/lab-keystone/analysis/prereg_2026-12-01_round3.json.

Run: python3 -I design_round3_2026_12_01.py   (numpy-free)
"""
import importlib.util
import json
import math
import os
import random

ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
OUT = ROOT + '/out'
DAY, RND, LAB = '2026-12-01', 'r3', 'lab-keystone'
REQ_DIR = '%s/requests/%s/%s/%s' % (OUT, DAY, RND, LAB)
ANA_DIR = '%s/labs/%s/analysis' % (OUT, LAB)
L = 10.0


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


P40 = load(ROOT + '/papers/P-0040/model.py', 'p0040_model')   # judged model under review (predict, _step, K)


def dists(pts):
    return [math.dist(pts[i], pts[j]) for i in range(len(pts)) for j in range(i + 1, len(pts))]


def setup(pts, dur, dt):
    return {
        'particles': [{'species': 'B', 'pos': [float(x), float(y)], 'vel': [0.0, 0.0]} for x, y in pts],
        'duration': dur,
        'sample_dt': dt,
    }


def request(seq, account, purpose, st, cites=None):
    d = {
        'request_id': '%s/%s/%s/%03d' % (DAY, RND, LAB, seq),
        'lab': LAB,
        'account': account,
        'purpose': purpose,
    }
    if cites:
        d['cites_paper'] = cites
    d['setup'] = st
    d['instruments'] = ['tracker']
    return d


def samples_ok(dur, dt):
    return dur / dt <= 2000 + 1e-9 and dur > 0 and dt > 0


# ---------- P-0040 review layouts ----------
def lattice(s, ox, oy):
    return [(round(ox + s * i, 6), round(oy + s * j, 6)) for i in range(4) for j in range(4)]


def jittered_search(seed, iters=200000):
    """Simulated annealing for a 16-point layout: maximise the minimum pair distance (capped at 3.2),
    keep every point inside [0.3, 9.7]^2 and every pair distance at most 13.3. Not a lattice."""
    rnd = random.Random(seed)

    def score(pts):
        d = dists(pts)
        pen = 0.0
        for x, y in pts:
            for c in (x, y):
                pen += max(0.0, 0.3 - c) * 10 + max(0.0, c - 9.7) * 10
        pen += max(0.0, max(d) - 13.3) * 10
        return min(min(d), 3.2) - pen

    pts = [[x, y] for x, y in lattice(3.1, 0.35, 0.35)]  # start from a 3.1 lattice, then jitter
    cur = score(pts)
    best = (cur, [p[:] for p in pts])
    for k in range(iters):
        frac = k / iters
        temp = 0.05 * (1 - frac) + 1e-5
        sig = 0.15 * (1 - frac) + 0.005
        i = rnd.randrange(16)
        old = pts[i][:]
        pts[i][0] += rnd.gauss(0, sig)
        pts[i][1] += rnd.gauss(0, sig)
        new = score(pts)
        if new >= cur or rnd.random() < math.exp((new - cur) / temp):
            cur = new
            if cur > best[0]:
                best = (cur, [p[:] for p in pts])
        else:
            pts[i] = old
    return best


def check_layout(pts):
    d = dists(pts)
    inside = all(0.0 <= c <= L for p in pts for c in p)
    return min(d), max(d), inside


def min_pred_sep(st):
    """Minimum pair separation along predict() samples (predict() itself refuses anything <= 2.5 or out of domain)."""
    pred = P40.predict(st)
    m = float('inf')
    for s in pred:
        ps = s['particles']
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                m = min(m, math.dist(ps[i]['pos'], ps[j]['pos']))
    return m


def build_review_layouts():
    out = []
    # 001: lower edge of the judged r_range (axis-aligned exact 3.0 minimum), T 1
    out.append(('lattice spacing 3.0, origin (0.5, 0.5): lower edge of r_range (min pair 3.0 exactly)', lattice(3.0, 0.5, 0.5)))
    # 002: upper edge (max pair 13.58, inside 13.6), T 1
    out.append(('lattice spacing 3.2, origin (0.2, 0.2): upper edge of r_range (max pair 13.58)', lattice(3.2, 0.2, 0.2)))
    # 003, 004: jittered layouts, all pairs inside [3.0, 13.6]; not lattices (the claim text excludes non-lattice layouts;
    # the judged domain (species, N, r_range) does not)
    for seed, label in ((11, 'jittered layout A (seed 11)'), (29, 'jittered layout B (seed 29)')):
        score, pts = jittered_search(seed)
        pts = [(round(x, 3), round(y, 3)) for x, y in pts]
        out.append(('%s, min pair %.3f, max pair %.3f' % (label, check_layout(pts)[0], check_layout(pts)[1]), pts))
    return out


# ---------- B-B tail (diagonal pair at rest) ----------
def diagonal_pair(r0):
    half = r0 / 2 / math.sqrt(2)
    a = (round(5 - half, 4), round(5 - half, 4))
    b = (round(5 + half, 4), round(5 + half, 4))
    return [a, b]


def radial_sim(r0, K_fn, T, H=0.001, rho=0.3505):
    """Two equal-mass B particles at rest on a line: each accelerates rho K(r)/r^2.5 toward the other."""
    r, v = r0, 0.0

    def acc(rr):
        return -2.0 * rho * K_fn(rr) / rr ** 2.5

    t = 0.0
    n = int(round(T / H))
    rs = [r]
    for _ in range(n):
        k1v = acc(r); k1r = v
        k2v = acc(r + 0.5 * H * k1r); k2r = v + 0.5 * H * k1v
        k3v = acc(r + 0.5 * H * k2r); k3r = v + 0.5 * H * k2v
        k4v = acc(r + H * k3r); k4r = v + H * k3v
        r += H / 6 * (k1r + 2 * k2r + 2 * k3r + k4r)
        v += H / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        t += H
        rs.append(r)
    return rs


def K_flat(r):
    return P40.K(r)


def K_lin(r):
    # linear continuation of the last P-0037 segment (8 to 9) beyond 9 (the claim's alternative: no flat tail)
    if r <= 9.0:
        return P40.K(r)
    slope = P40.K(9.0) - P40.K(8.0)
    return P40.K(9.0) + slope * (r - 9.0)


def main():
    os.makedirs(REQ_DIR, exist_ok=True)
    os.makedirs(ANA_DIR, exist_ok=True)
    report = {'review_layouts': [], 'grant': {}, 'tail': []}

    # ---- review account, cites P-0040 ----
    requests = []
    layouts = build_review_layouts()
    for idx, (label, pts) in enumerate(layouts):
        mn, mx, inside = check_layout(pts)
        assert len(pts) == 16 and inside and 3.0 <= mn and mx <= 13.6, (label, mn, mx)
        st = setup(pts, 1.0, 0.0005)
        assert samples_ok(1.0, 0.0005)
        ps = min_pred_sep(st)  # raises if P-0040 predict() refuses the run
        report['review_layouts'].append({'label': label, 'min_pair': mn, 'max_pair': mx,
                                         'predicted_min_sep': ps, 'cost_est': 1 + 0.02 * 16 * 1.0})
        purpose = ('Review of P-0040 (lab-b, 16 B at rest, pure pair sum rho 0.3505): edge-of-domain run, %s, T 1, '
                   'tracker. Pre-registered prediction is P-0040 predict() itself; judged bar 0.021 (3 x 0.007).' % label)
        requests.append(request(idx + 1, 'review', purpose[:500], st, cites='P-0040'))

    # ---- research account: B-B tail beyond 9 (diagonal pair) ----
    tail_specs = [(10.5, 6.0, 0.003), (12.5, 6.0, 0.003)]
    for k, (r0, T, dt) in enumerate(tail_specs):
        assert samples_ok(T, dt), (T, dt, T / dt)
        pts = diagonal_pair(r0)
        st = setup(pts, T, dt)
        flat = radial_sim(r0, K_flat, T)
        lin = radial_sim(r0, K_lin, T)
        report['tail'].append({'r0': r0, 'T': T, 'sample_dt': dt, 'pair': pts,
                               'dist_check': dists(pts)[0],
                               'flat_tail_r_final': flat[-1], 'linear_tail_r_final': lin[-1],
                               'linear_minus_flat_at_final_per_particle': (lin[-1] - flat[-1]) / 2.0,
                               'cost_est': 1 + 0.02 * 2 * T})
        purpose = ('Research: B-B pair at rest on the diagonal, r0 %.1f, T %.1f. Tests the K tail beyond 9 that P-0040 '
                   'leaves unclaimed: flat K beyond 9 (P-0040) predicts r(T)=%.4f; a linear continuation of the last '
                   'segment predicts %.4f. Pre-registered.' % (r0, T, flat[-1], lin[-1]))
        requests.append(request(5 + k, 'research', purpose[:500], st))

    # ---- grant account: main event (N = 16 B, 4x4, spacing 3.3, origin 0.05, T 1.5) ----
    grid = lattice(3.3, 0.05, 0.05)
    assert len(grid) == 16 and check_layout(grid)[2]
    dur, dt = 1.5, 0.00075
    assert samples_ok(dur, dt)
    # pure pair sum, rho 0.3505, P-0037 table, walls at 0 and 10 (P-0040 integrator and walls, K table unchanged)
    h = 0.00025
    x = [[float(a), float(b)] for a, b in grid]
    v = [[0.0, 0.0] for _ in x]
    species = ['B'] * 16
    n_steps = int(round(dur / h))
    min_sep = float('inf')
    min_t = None
    for s in range(1, n_steps + 1):
        x, v = P40._step(x, v, h)
        if s % 4 == 0:  # check contact every 0.001
            d = dists(x)
            m = min(d)
            if m < min_sep:
                min_sep, min_t = m, s * h
    grant_setup = setup(grid, dur, dt)
    report['grant'] = {'layout': 'lattice spacing 3.3 origin 0.05', 'max_pair_initial': max(dists(grid)),
                       'predicted_min_sep_over_run': min_sep, 'min_sep_at_t': min_t,
                       'cost_est': 1 + 0.02 * 16 * dur, 'samples': dur / dt}
    requests.append(request(7, 'grant',
                            'Main event (grant): sixteen B at rest on a 4x4 lattice, spacing 3.3, origin 0.05, T 1.5, '
                            'tracker, 2000 samples. Question: does the pure pair sum (rho 0.3505, P-0037 table) hold at '
                            'N = 16 to 0.002 of the side? Pre-registered rule in analysis/prereg_2026-12-01_round3.json.',
                            grant_setup))

    # write requests
    for r in requests:
        seq = int(r['request_id'].split('/')[-1])
        with open('%s/%03d.json' % (REQ_DIR, seq), 'w') as f:
            json.dump(r, f, indent=2)
            f.write('\n')

    # pre-registration
    prereg = {
        'round': 3, 'date': DAY, 'lab': LAB,
        'written_before': 'results of 2026-12-01/r3/lab-keystone/001-007',
        'grant_007': {
            'question': 'Does the pure pair sum (rho 0.3505, P-0037 table) hold at N = 16 (4x4, spacing 3.3, T 1.5)?',
            'predicted_min_sep': report['grant']['predicted_min_sep_over_run'],
            'consistent': 'best-fit global rho within 2 sigma of 0.3505 AND time-binned mean residual RMS <= 0.02 (0.002 L) AND no trend',
            'falsified': 'best-fit rho more than 5 sigma from 0.3505, or time-binned mean residual RMS > 0.05 (0.005 L), or a time trend in the residual',
            'note': 'The judged RMSE (noise floor about 0.005 L) cannot resolve 0.002 L. The fit and the time-binned mean residual are the test.',
        },
        'review_P0040_001_004': {
            'bar': 'judged RMSE/L <= 0.021 for each run (3 x 0.007)',
            'note': 'Judged bar passes for the zero-force null too (P-0040 notes this). The judged bar is a consistency check.',
            'layouts': report['review_layouts'],
        },
        'tail_005_006': {
            'question': 'Does the B-B force at r 10.5 to 12.5 follow the flat K tail (P-0040) or a linear continuation?',
            'rule': 'Fit a per-run rho scale on the flat-tail model; decide by the separation at T against the two predictions; '
                    'separation difference at T above 5 sigma of stat error decides.',
            'runs': report['tail'],
        },
    }
    with open('%s/prereg_2026-12-01_round3.json' % ANA_DIR, 'w') as f:
        json.dump(prereg, f, indent=2)
        f.write('\n')

    print(json.dumps(report, indent=2, default=float))


if __name__ == '__main__':
    main()
