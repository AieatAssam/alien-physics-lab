# Where do identical-input dt 0.0025 runs first disagree? Reads only lab-c's own results.
# Runs: 2026-12-03 r1 007-009 and r3 001-006 (identical setups: two A at (2.5,5) and (7.5,5), at rest, T=4).
# Prints the separation (particle 0 to 1, tracker-measured) at selected times for each run,
# and the first time at which the spread across runs exceeds 0.2 (tracker noise sd 0.05 per coord).
import json, math, os, sys
ROOT = os.getcwd()
runs = [('r1', f'{i:03d}') for i in (7, 8, 9)] + [('r3', f'{i:03d}') for i in range(1, 7)]
data = {}
for rnd, n in runs:
    r = json.load(open(os.path.join(ROOT, 'results', '2026-12-03', rnd, 'lab-c', n + '.json')))
    sep = {}
    for s in r['samples']:
        p = {q['id']: q['pos'] for q in s['particles']}
        sep[round(s['t'], 6)] = math.dist(p[0], p[1])
    data[f'{rnd}/{n}'] = sep
times = sorted(set.intersection(*[set(d) for d in data.values()]))
show = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0]
print('run        ' + ' '.join(f'{t:>6.2f}' for t in show))
for k, d in data.items():
    print(f'{k:10s} ' + ' '.join(f'{d[min(d, key=lambda x: abs(x - t))]:6.3f}' for t in show))
first = None
for t in times:
    vals = [d[t] for d in data.values()]
    if max(vals) - min(vals) > 0.2:
        first = t; break
print('first time spread > 0.2:', first)
# minimum separation over the run, per run (contact indicator)
for k, d in data.items():
    tmin = min(d, key=d.get)
    print(f'{k:10s} min sep {d[tmin]:.3f} at t={tmin:.4f}')
