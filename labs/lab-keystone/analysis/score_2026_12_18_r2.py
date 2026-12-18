import json, math, sys
base = sys.argv[1]
for n in ['001','002','003','004']:
    d = json.load(open(f'{base}/{n}.json'))
    s = d['samples']
    rows = []
    for smp in s:
        p = smp['particles']
        a, b = p[0]['pos'], p[1]['pos']
        sep = math.hypot(a[0]-b[0], a[1]-b[1])
        wall = min(min(x,10-x) for q in p for x in q['pos'])
        rows.append((smp['t'], sep, wall))
    mx = max(rows, key=lambda r: r[1])
    mn = min(rows, key=lambda r: r[1])
    print(f'== {n} status={d.get("status")} n={len(s)} max_sep={mx[1]:.3f} at t={mx[0]:.2f}  min_sep={mn[1]:.3f} at t={mn[0]:.2f}')
    for t, sep, wall in rows:
        if abs(round(t/0.5) - t/0.5) < 1e-6 or abs(t-6.0)<1e-9:
            print(f'   t={t:5.2f} sep={sep:6.3f} wall_clearance={wall:5.2f}')
