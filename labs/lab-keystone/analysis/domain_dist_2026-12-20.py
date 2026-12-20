"""Error distribution of the candidate pair-sum law inside candidate claim domains.
Input: /tmp/corpus_scores.json written by score_corpus_pairsum_2026-12-20.py (all ok runs with N >= 2).
Domain test: 2 <= N <= NMAX, species drawn from {A,B,C}, every initial pair distance in [LO, HI] (tolerance 1e-3)."""
import json, sys
rows = json.load(open('/tmp/corpus_scores.json'))
def dist_stats(name, sel):
    e = sorted(r['err'] for r in sel)
    if not e:
        print(f'{name}: n=0'); return
    q = lambda f: e[min(len(e) - 1, int(f * len(e)))]
    fr = lambda th: sum(x > th for x in e) / len(e)
    print(f'{name}: n={len(e)} med={q(.5):.4f} p80={q(.8):.3f} p90={q(.9):.3f} p95={q(.95):.3f} '
          f'frac>0.021={fr(0.021):.3f} frac>0.05={fr(0.05):.3f} frac>0.1={fr(0.1):.3f} frac>0.2={fr(0.2):.3f} frac>0.3={fr(0.3):.3f}')
for NMAX in [3, 4]:
    for lo, hi in [(5.0, 9.0), (4.0, 9.0), (2.5, 9.0)]:
        sel = [r for r in rows if 2 <= r['N'] <= NMAX and lo - 1e-3 <= r['dmin0'] and r['dmax0'] <= hi + 1e-3]
        dist_stats(f'N<={NMAX} ABC all-moving r[{lo},{hi}]', sel)
        dist_stats(f'   static only', [r for r in sel if not r['moving']])
        dist_stats(f'   moving only', [r for r in sel if r['moving']])
