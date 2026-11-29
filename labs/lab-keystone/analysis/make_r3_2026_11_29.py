"""Round 3 (2026-11-29), lab-keystone. Pre-registers and files the fine-sampling r0 scan.

Why: r2/001 and r2/002 (sample_dt 0.01, 101 samples) gave residuals that are white with sd 0.05
(resid_whiteness_2026_11_29.py). At 2000 samples (sample_dt 0.0005) the same cost gives sigma_s about
sqrt(101/2001) = 0.22 times the old value. Cost is 1 + 0.02 * N * T, independent of sample_dt.

Writes: prereg_2026-11-29_r3.json (before the requests), then out/requests/2026-11-29/r3/lab-keystone/00k.json.
Run: python3 -I make_r3_2026_11_29.py
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pairsum as PS  # noqa: E402

ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
OUT = os.path.join(HERE, '..', '..', '..', 'requests', '2026-11-29', 'r3', 'lab-keystone')
DAY, RND, LAB = '2026-11-29', 'r3', 'lab-keystone'
T, DT = 1.0, 0.0005

def horiz(r0):
    return [[5.0 - r0 / 2, 5.0], [5.0 + r0 / 2, 5.0]]

def vert(r0):
    return [[5.0, 5.0 - r0 / 2], [5.0, 5.0 + r0 / 2]]

# (label, layout, r0, predictions: H-local / H-ramp / flat-offset)
RUNS = [
    ('001', 'horizontal', 3.0,  {'H-local': 1.00, 'H-ramp': 1.00, 'flat-1.04': 1.04}),
    ('002', 'horizontal', 3.25, {'H-local': 1.00, 'H-ramp': 1.02, 'flat-1.04': 1.04}),
    ('003', 'horizontal', 3.5,  {'H-local': 1.04, 'H-ramp': 1.04, 'flat-1.04': 1.04}),
    ('004', 'horizontal', 3.75, {'H-local': 1.00, 'H-ramp': 1.05, 'flat-1.04': 1.04}),
    ('005', 'horizontal', 4.5,  {'H-local': 1.00, 'H-ramp': 1.05, 'flat-1.04': 1.04}),
    ('006', 'vertical',   3.5,  {'H-local': 1.04, 'H-ramp': 1.04, 'flat-1.04': 1.04}),
]

def setup(layout, r0):
    pos = horiz(r0) if layout == 'horizontal' else vert(r0)
    return [{'species': 'A', 'pos': p, 'vel': [0.0, 0.0]} for p in pos]

def min_sep(parts, s):
    sp = [p['species'] for p in parts]; pos = [p['pos'] for p in parts]; vel = [p['vel'] for p in parts]
    traj = PS.simulate(sp, pos, vel, T, DT, kscale=s)
    return min(math.dist(f[0], f[1]) for f in traj)

if __name__ == '__main__':
    prereg = {
        'lab': LAB, 'date': DAY, 'round': 3,
        'filed_in': 'round 3 (requests 2026-11-29/r3/lab-keystone/001 to 006, research account); written before the runs',
        'model': 'A-A pair sum, P-0029 table with flat clamp below r = 5, RK4 h = 1e-3, specular walls; single scale s by chi2 '
                 '(sigma 0.05 per coordinate), grid 0.94 to 1.10 (scale_fit_2026_11_28.fit).',
        'sampling': 'sample_dt 0.0005, duration 1.0 (2000 samples). Residual check: white, sd 0.05 (resid_whiteness_2026_11_29.py).',
        'expected_sigma_s': 'about 0.22 x the 101-sample sigma: r0 3.0 0.002, r0 3.25 0.003, r0 3.5 0.004, r0 3.75 0.005, r0 4.5 0.008.',
        'hypotheses': {
            'H-local': 'offset confined near r0 3.5: s = 1.00 at 3.0, 3.25, 3.75, 4.5; 1.04 at 3.5.',
            'H-ramp': 's rises from 1.00 at 3.0 to 1.04 at 3.5 and keeps rising: 1.02 at 3.25, 1.05 at 3.75 and 4.5.',
            'flat-1.04': 'constant offset for r >= 3.25 (already excluded at 3.0 by round-3 run 005, kept as a control).',
        },
        'decision': 'For each run, compare s with each hypothesis. A point decides for a hypothesis only if it lies more than 2 sigma '
                    'from the others. Do not stack a fitted slope on the 6 points without a fit that states its own sigma.',
        'contact_check': 'min separation over T = 1 at s = 0.94 and 1.10 must stay above 1.0 (recorded below).',
        'falsifier': 'chi2/dof above 1.5 at the minimum, or residual sd far from 0.05, means the model form or sigma is wrong. '
                     'Make no claim from that run.',
        'runs': [],
    }
    for lab_nnn, layout, r0, preds in RUNS:
        parts = setup(layout, r0)
        ms_lo, ms_hi = min_sep(parts, 0.94), min_sep(parts, 1.10)
        prereg['runs'].append({'request': '%s/%s/%s/%s' % (DAY, RND, LAB, lab_nnn), 'layout': layout, 'r0': r0,
                               'predictions': preds, 'min_sep_s094': round(ms_lo, 3), 'min_sep_s110': round(ms_hi, 3)})
        assert min(ms_lo, ms_hi) > 1.0, 'contact check failed for %s' % lab_nnn
    with open(os.path.join(HERE, 'prereg_2026-11-29_r3.json'), 'w') as f:
        json.dump(prereg, f, indent=1)
    os.makedirs(OUT, exist_ok=True)
    for lab_nnn, layout, r0, _ in RUNS:
        req = {
            'request_id': '%s/%s/%s/%s' % (DAY, RND, LAB, lab_nnn),
            'lab': LAB, 'account': 'research',
            'purpose': ('Research: A-A pair at rest, r0 %.2f, %s, centred, T 1, tracker, sample_dt 0.0005 (2000 samples). '
                        'Maps the r0 scale offset with 20x the samples of r2/001-002. Pre-registered in prereg_2026-11-29_r3.json.'
                        % (r0, layout)),
            'setup': {'particles': setup(layout, r0), 'duration': T, 'sample_dt': DT},
            'instruments': ['tracker'],
        }
        with open(os.path.join(OUT, lab_nnn + '.json'), 'w') as f:
            json.dump(req, f, indent=1)
    print('prereg and %d requests written' % len(RUNS))
