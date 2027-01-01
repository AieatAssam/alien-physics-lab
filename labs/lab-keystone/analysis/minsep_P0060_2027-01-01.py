"""Minimum predicted pairwise separation over each of the 14 cited runs, using out/papers/P-0060/model.py. Run: python3 -B -I."""
import importlib.util, json, math
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
spec = importlib.util.spec_from_file_location('m', ROOT + '/out/papers/P-0060/model.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for b in ('2026-12-30', '2026-12-31'):
    for n in range(1, 8):
        rid = f'{b}/r3/lab-keystone/{n:03d}'
        rq = json.load(open(f'{ROOT}/requests/{rid}.json'))
        pred = m.predict(rq['setup'])
        mins = min(math.dist(s['particles'][i]['pos'], s['particles'][j]['pos'])
                   for s in pred for i in range(len(s['particles'])) for j in range(i + 1, len(s['particles'])))
        print(rid, f'min predicted sep {mins:.3f}')
