"""Summarise request/result pairs: setup, min/max pair separation over time, census events.
Usage: python3 -I summarise_runs_2026-12-11.py <ROOT> <day/rnd/lab/nnn> ...
"""
import json, math, sys
ROOT = sys.argv[1]
for rid in sys.argv[2:]:
    day, rnd, lab, n = rid.split('/')
    req = json.load(open('%s/requests/%s/%s/%s/%s.json' % (ROOT, day, rnd, lab, n)))
    res = json.load(open('%s/results/%s/%s/%s/%s.json' % (ROOT, day, rnd, lab, n)))
    sp = ''.join(p['species'] for p in req['setup']['particles'])
    ps = req['setup']['particles']
    d0 = [math.dist(ps[i]['pos'], ps[j]['pos']) for i in range(len(ps)) for j in range(i+1, len(ps))]
    mins = []
    for s in res['samples']:
        P = s['particles']
        if len(P) < 2:
            continue
        dm = min(math.dist(P[i]['pos'], P[j]['pos']) for i in range(len(P)) for j in range(i+1, len(P)))
        mins.append((dm, s['t']))
    mn = min(mins) if mins else (float('nan'), float('nan'))
    print('%s N=%d sp=%s T=%.1f r0=[%.2f..%.2f] minsep=%.3f@t=%.2f samples=%d cost=%s events=%d' % (
        rid, len(ps), sp, req['setup']['duration'], min(d0) if d0 else 0, max(d0) if d0 else 0,
        mn[0], mn[1], len(res['samples']), res.get('cost'), len(res.get('events', []))))
    for e in res.get('events', [])[:4]:
        print('    event', json.dumps(e)[:200])
