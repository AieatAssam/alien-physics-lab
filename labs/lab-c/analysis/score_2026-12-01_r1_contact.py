"""Pre-registered scorer (rule in out/labs/lab-c/NOTEBOOK.md, 2026-12-01 round 1, written before reading 001-008).
Requests 2026-12-01/r1/lab-c/001-004 (dt 0.003) and 005-008 (dt 0.0045): A at (2.5,5) and (7.5,5), at rest, T 4.0.
Spread at time t = max over runs of pair separation minus min over runs (measured positions).
Rule: dt 0.003 reproducible if max spread over t <= 4.0 is <= 0.5. dt 0.0045 reproducible if same spread <= 0.5.
Non-reproducible if any spread > 0.5 at t >= 3.0. H-contact-gated supported if 0.003 reproducible and 0.0045 not.
"""
import json, math, os
REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
DATE = "2026-12-01/r1/lab-c"

def load(n):
    res = json.load(open(os.path.join(REPO, "results", DATE, "%03d.json" % n)))
    return res

def seps(res):
    out = {}
    for s in res["samples"]:
        t = round(s["t"], 6)
        out[t] = math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"])
    return out

def group(ids):
    rs = {n: load(n) for n in ids}
    st = {n: rs[n]["status"] for n in ids}
    if any(v != "ok" for v in st.values()):
        return None, st
    ss = {n: seps(rs[n]) for n in ids}
    common = set.intersection(*[set(s) for s in ss.values()])
    spread = {t: max(ss[n][t] for n in ids) - min(ss[n][t] for n in ids) for t in common}
    return (ss, spread, rs), st

def report(name, ids, tmax_rule, tmin_falsify):
    g, st = group(ids)
    print(name, "status", st)
    if g is None:
        return None
    ss, spread, rs = g
    ts = sorted(spread)
    m_all = max(spread[t] for t in ts if t <= tmax_rule + 1e-9)
    m_late = max([spread[t] for t in ts if t >= tmin_falsify - 1e-9] or [0.0])
    print("  common samples", len(ts), "max spread t<=%.1f: %.3f" % (tmax_rule, m_all),
          "max spread t>=%.1f: %.3f" % (tmin_falsify, m_late))
    # time of first sep below 6.0 and minimum separation per run
    for n in ids:
        s = ss[n]
        tmin = min(s, key=lambda t: s[t])
        tmin_at = min(s.values())
        first_below = next((t for t in sorted(s) if s[t] < 4.0), None)
        print("   run %03d  sep(0)=%.3f sep(4)=%.3f  min=%.3f at t=%.2f  first<4.0 at t=%s"
              % (n, s[min(s)], s[max(s)], tmin_at, tmin, first_below))
    return m_all, m_late, spread

g003 = report("dt 0.003", [1, 2, 3, 4], 4.0, 3.0)
g0045 = report("dt 0.0045", [5, 6, 7, 8], 4.0, 3.0)
if g003 and g0045:
    rep003 = g003[0] <= 0.5
    rep0045 = g0045[0] <= 0.5
    nonrep0045 = g0045[1] > 0.5
    print("dt0.003 reproducible:", rep003, "| dt0.0045 reproducible:", rep0045, "| dt0.0045 non-reproducible (late>0.5):", nonrep0045)
    if rep003 and not rep0045:
        print("VERDICT H-contact-gated: supported")
    elif rep003 and rep0045:
        print("VERDICT H-contact-gated: refuted")
    else:
        print("VERDICT H-contact-gated: inconclusive")
