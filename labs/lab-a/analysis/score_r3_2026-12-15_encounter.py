"""Score 2026-12-15/r3/lab-a 001-007 (B-B encounter study, r0 8, tangential +-0.22/0.25/0.15, and a third
at-rest r0 8.5 replicate). Pre-registered before data (2026-12-15):
  H_det  (deterministic): repeat pairs stay within tracker noise (mean max-particle diff < 0.15) for the whole run.
  H_rand (not reproducible): a repeat pair splits (repdiff > 0.4 for 3 consecutive samples) after the closest approach.
  Census: species labels constant; no events.
Also reports K-law RMSE/L up to T20 and T10 (law is trusted to pericentre ~1; below ~0.5 the law clamps r at 0.5).
Run: python3 -I score_r3_2026-12-15_encounter.py"""
import importlib.util, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", os.path.join(ROOT, "labs/lab-a/analysis/triple_additivity_2026-12-13.py"))
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
def rid(n): return "2026-12-15/r3/lab-a/%03d" % n

def split_time(ma, mb):
    ts = sorted(set(ma) & set(mb)); run = 0
    for t in ts:
        d = max(math.dist(ma[t][i], mb[t][i]) for i in range(2))
        run = run + 1 if d > 0.4 else 0
        if run >= 3:
            return ts[ts.index(t) - 2]
    return None

def pair_report(a, b):
    ra, ma = ta.load(rid(a)); rb, mb = ta.load(rid(b))
    ts = sorted(set(ma) & set(mb))
    mean_diff = sum(max(math.dist(ma[t][i], mb[t][i]) for i in range(2)) for t in ts) / len(ts)
    st = split_time(ma, mb)
    minsep = min(math.dist(ma[t][0], ma[t][1]) for t in ts)
    print(f"{rid(a)[-3:]} vs {rid(b)[-3:]}: mean repdiff {mean_diff:.3f}  split_time {st}  "
          f"min measured sep (rep1) {minsep:.2f}  -> {'H_det' if st is None else 'H_rand'}")
    return ma, mb, st

def law_report(n):
    req, meas = ta.load(rid(n)); law = ta.run(req)
    print(f"  {rid(n)[-3:]} K-law RMSE/L t<=10 {ta.rmse_upto(law, meas, range(2), 10):.4f}  t<=20 {ta.rmse_upto(law, meas, range(2), 20):.4f}")

def census_check(n):
    res = __import__("json").load(open(os.path.join(ROOT, f"results/2026-12-15/r3/lab-a/{n:03d}.json")))
    labs = {p.get("species") for s in res["samples"] for p in s["particles"]}
    print(f"  {rid(n)[-3:]} census species seen {sorted(x for x in labs if x)} events {res.get('events')}")

for a, b in [(1, 2), (3, 4), (5, 6)]:
    pair_report(a, b)
for n in range(1, 8):
    law_report(n)
    census_check(n)
# third replicate of the at-rest setup against both earlier replicates (2026-12-12 r3 001/002, T30)
req_a, ma = ta.load("2026-12-15/r3/lab-a/007")
for other in ["2026-12-12/r3/lab-a/001", "2026-12-12/r3/lab-a/002"]:
    _, mo = ta.load(other)
    ts = sorted(set(ma) & set(mo))
    dd = lambda lo, hi: round(sum(max(math.dist(ma[t][i], mo[t][i]) for i in range(2)) for t in ts if lo < t <= hi) /
                              max(1, sum(1 for t in ts if lo < t <= hi)), 3)
    print(f"007 vs {other[-3:]}: repdiff t<=12 {dd(0,12)}, t 12-16 {dd(12,16)}, t 16-20 {dd(16,20)}")
