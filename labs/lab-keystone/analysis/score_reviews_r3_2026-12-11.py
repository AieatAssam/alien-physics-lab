"""Score the Keystone review runs against P-0047 and P-0048 and check review JSON shape.
Usage: python3 -I score_reviews_r3_2026-12-11.py <repo_root> <out_root>
Uses the repo's review_error.py (scoring only) and prints the table in the notebook.
"""
import importlib.util, json, re, sys

ROOT, OUT = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location('re_', ROOT + '/labs/lab-keystone/analysis/review_error.py')
re_ = importlib.util.module_from_spec(spec); spec.loader.exec_module(re_)

RUNS = ['2026-12-07/r1/lab-keystone/001', '2026-12-07/r1/lab-keystone/006'] + \
       ['2026-12-11/r2/lab-keystone/%03d' % i for i in range(1, 7)]
BAR = {'P-0047': 3 * 0.008, 'P-0048': 3 * 0.03}

for pid, bar in BAR.items():
    model = re_.load_model(pid)
    n_in = n_ok = 0
    for rid in RUNS:
        rmse, err, sp, n, dmin, dmax, T, ev = re_.run_error(model, rid)
        ok = err <= bar
        n_in += 1; n_ok += ok
        print('%s %s sp=%s N=%d sep=[%.2f,%.2f] T=%.0f error=%.5f bar=%.3f %s' % (
            pid, rid, sp, n, dmin, dmax, T, err, bar, 'within' if ok else 'ABOVE'))
    print('%s: %d/%d cited in-domain runs within bar -> %s' % (
        pid, n_ok, n_in, 'replicated' if n_ok >= 3 else 'not replicated by count'))

for pid in BAR:
    d = json.load(open('%s/reviews/%s/lab-keystone.json' % (OUT, pid)))
    assert re.fullmatch(r'P-\d{4}', d['paper_id']) and d['lab'] == 'lab-keystone'
    assert all(re.fullmatch(r'\d{4}-\d{2}-\d{2}/r\d+/lab-[a-z0-9-]+/\d{3}', e) for e in d['evidence'])
    assert len(d['comment']) <= 2000
    print(pid, 'review JSON ok:', d['verdict'], len(d['evidence']), 'evidence,', len(d['comment']), 'chars')
