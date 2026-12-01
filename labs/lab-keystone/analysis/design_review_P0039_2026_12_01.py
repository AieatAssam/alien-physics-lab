"""Design of review-account runs against P-0039 (lab-a, Plumbline): A/B pairs at rest, r0 in [6.5, 7.5].

For each candidate setup, find the longest duration (on a 0.5 grid, up to 12) for which P-0039's own predict() does not raise
(it raises when the predicted pair separation reaches 2.5 or below, and when r0 is outside its own [3.9, 7.1] window).
Also reports the predicted minimum separation over the run, so the run stays clear of the 2.5 contact cut.

Usage: python3 -I design_review_P0039_2026_12_01.py
"""
import importlib.util
import math

ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


P0039 = load('%s/papers/P-0039/model.py' % ROOT, 'p0039')


def setup(species, r0, T, y=5.0):
    # horizontal pair, centred near x = 5.25, axis aligned so the r-range edge is exact in floating point
    if r0 == 6.5:
        xs = (2.0, 8.5)
    elif r0 == 7.0:
        xs = (1.5, 8.5)
    elif r0 == 7.1:
        xs = (1.5, 8.6)
    elif r0 == 7.5:
        xs = (1.0, 8.5)
    else:
        raise ValueError(r0)
    parts = [{'species': species[0], 'pos': [xs[0], y], 'vel': [0.0, 0.0]},
             {'species': species[1], 'pos': [xs[1], y], 'vel': [0.0, 0.0]}]
    return {'particles': parts, 'duration': T, 'sample_dt': T / 2000.0}


def min_pred_sep(setup_):
    # predict on a coarse 2000-sample grid already; min separation over the stored samples
    try:
        samples = P0039.predict(setup_)
    except ValueError as e:
        return None, str(e)[:60]
    best = min(math.dist(s['particles'][0]['pos'], s['particles'][1]['pos']) for s in samples)
    return best, ''


def longest_ok(species, r0):
    best = None
    T = 0.5
    while T <= 12.0 + 1e-9:
        ms, err = min_pred_sep(setup(species, r0, round(T, 3)))
        if ms is None:
            break
        best = (round(T, 3), ms)
        T += 0.5
    return best


if __name__ == '__main__':
    for sp in [('A', 'A'), ('A', 'B'), ('B', 'B')]:
        for r0 in [6.5, 7.0, 7.1]:
            res = longest_ok(sp, r0)
            print('%s-%s r0 %.2f: longest scoreable T on 0.5 grid = %s' % (sp[0], sp[1], r0, res))
    # sanity: predict() refuses r0 above its own window
    try:
        P0039.predict(setup(('A', 'A'), 7.5, 1.0))
        print('r0 7.5: predict accepted (unexpected)')
    except Exception as e:
        print('r0 7.5 (paper claim window edge): predict refuses -> %s' % str(e)[:90])
