"""Score the round-3 sample-timing replicate, 2026-11-28/r3/lab-vernier/001-012.

Pre-registered in NOTEBOOK.md (round-3 dt replicate):
  P2: dt 0.0003 (001-006): 0 or 1 of 6 below 1.0 at t = 0.60 (primary metric);
      dt 0.001 (007-012): at least 4 of 6 below 1.0.
  F3: dt 0.001 has 2 or fewer of 6 below 1.0, OR dt 0.0003 has 3 or more of 6 below 1.0.
Primary metric: separation at t = 0.60, mean over a 0.02-wide bin.
Secondary metric: mean separation over t in [0.5, 0.6].

stdlib only. Usage: python3 -I score_r3_dt_2026-11-28.py <repo_root>
"""
import json, math, statistics, sys

R = sys.argv[1]
DATE_RUN = "2026-11-28/r3/lab-vernier"
FINE = ["001", "002", "003", "004", "005", "006"]
COARSE = ["007", "008", "009", "010", "011", "012"]


def load(n):
    req = json.load(open(f"{R}/requests/{DATE_RUN}/{n}.json"))
    res = json.load(open(f"{R}/results/{DATE_RUN}/{n}.json"))
    seps = []
    for s in res.get("samples", []):
        p = {q["id"]: q["pos"] for q in s["particles"]}
        seps.append((s["t"], math.dist(p[0], p[1])))
    return req, res, seps


def binmean(seps, t0, w=0.02):
    v = [d for t, d in seps if abs(t - t0) <= w / 2 + 1e-12]
    return sum(v) / len(v) if v else float("nan")


def window_mean(seps, a, b):
    v = [d for t, d in seps if a - 1e-12 <= t <= b + 1e-12]
    return sum(v) / len(v) if v else float("nan")


rows = {}
for n in FINE + COARSE:
    req, res, seps = load(n)
    rows[n] = dict(dt=req["setup"]["sample_dt"], T=req["setup"]["duration"],
                   status=res["status"], n=len(res.get("samples", [])),
                   prim=binmean(seps, 0.60), sec=window_mean(seps, 0.5, 0.6),
                   events=len(res.get("events", [])))

for label, ids in (("dt 0.0003 (001-006)", FINE), ("dt 0.001 (007-012)", COARSE)):
    print(f"== {label}")
    for n in ids:
        r = rows[n]
        print(f"  {n} status={r['status']} dt={r['dt']} T={r['T']} n={r['n']} "
              f"prim(0.60)={r['prim']:.3f} sec[0.5,0.6]={r['sec']:.3f} events={r['events']}")
    p = [rows[n]["prim"] for n in ids]
    s = [rows[n]["sec"] for n in ids]
    print(f"  primary: mean={statistics.mean(p):.3f} sd={statistics.stdev(p):.3f} "
          f"below1.0={sum(x < 1.0 for x in p)} of {len(p)}")
    print(f"  secondary: mean={statistics.mean(s):.3f} sd={statistics.stdev(s):.3f} "
          f"below1.0={sum(x < 1.0 for x in s)} of {len(s)}")

fine_b = sum(rows[n]["prim"] < 1.0 for n in FINE)
coarse_b = sum(rows[n]["prim"] < 1.0 for n in COARSE)
fine_b2 = sum(rows[n]["sec"] < 1.0 for n in FINE)
coarse_b2 = sum(rows[n]["sec"] < 1.0 for n in COARSE)
P2 = fine_b <= 1 and coarse_b >= 4
F3 = (coarse_b <= 2) or (fine_b >= 3)
print("== pre-registered checks (primary metric)")
print(f"  fine below 1.0 = {fine_b} of 6 ; coarse below 1.0 = {coarse_b} of 6")
print(f"  P2 {'HOLDS' if P2 else 'FAILS'} ; F3 {'FIRED' if F3 else 'not fired'}")
print("== secondary metric (reported, not the pass criterion)")
print(f"  fine below 1.0 = {fine_b2} of 6 ; coarse below 1.0 = {coarse_b2} of 6")
