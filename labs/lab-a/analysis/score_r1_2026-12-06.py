"""Score lab-a round-1 (2026-12-06) runs 001-012 against P-0043 predict().

Pre-registered (notebook, make_2026-12-06_r1.py): pass bar RMSE/L <= 0.010 per run;
refuted if >= 2 runs in one config exceed 0.020. Discrimination: law-vs-null >= 0.010.
Metric: RMSE over particles and samples of position difference, divided by L = 10.
Run: python3 -I out/labs/lab-a/analysis/score_r1_2026-12-06.py
"""
import importlib.util
import json
import math
import os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p43", os.path.join(ROOT, "papers/P-0043/model.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
L = 10.0


def rmse_over_L(pred, meas):
    s, n = 0.0, 0
    for pp, mm in zip(pred, meas):
        for a, b in zip(pp, mm):
            s += (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
            n += 2
    return math.sqrt(s / n) / L


def min_sep(traj):
    best = 1e9
    for pp in traj:
        for i in range(len(pp)):
            for j in range(i + 1, len(pp)):
                best = min(best, math.dist(pp[i], pp[j]))
    return best


names = {1: "AA_found", 2: "AA_found", 3: "AA_found", 4: "AB_found", 5: "AB_found",
         6: "AAA_found", 7: "AAA_found", 8: "BBB_found", 9: "BBB_found",
         10: "ABAB_sq", 11: "ABAB_sq", 12: "ABAB_sq"}
rows = []
for i in range(1, 13):
    req = json.load(open(os.path.join(ROOT, f"requests/2026-12-06/r1/lab-a/{i:03d}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/2026-12-06/r1/lab-a/{i:03d}.json")))
    setup = req["setup"]
    meas_samples = sorted(res["samples"], key=lambda s: s["t"])
    meas = [[p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in meas_samples]
    pred_s = m.predict(setup)
    pred = [[p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in pred_s]
    assert len(pred) == len(meas), (i, len(pred), len(meas))
    e_law = rmse_over_L(pred, meas)
    saved = m.K_TAB
    m.K_TAB = (0.0,) * 5
    null = [[p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in m.predict(setup)]
    m.K_TAB = saved
    e_null = rmse_over_L(null, meas)
    r0 = min(math.dist(a["pos"], b["pos"]) for k, a in enumerate(setup["particles"])
             for b in setup["particles"][k + 1:])
    rows.append(dict(i=i, cfg=names[i], T=setup["duration"], N=len(setup["particles"]),
                     e_law=e_law, e_null=e_null, meas_min=min_sep(meas), pred_min=min_sep(pred),
                     r0=r0, status=res.get("status"), events=len(res.get("events", []))))
    print(f"{i:03d} {names[i]:11s} T={setup['duration']:<4} N={len(setup['particles'])} "
          f"law {e_law:.4f} null {e_null:.4f} disc {e_null - e_law:+.4f} "
          f"min r0 {r0:.2f} meas_min {min(meas_min for meas_min in [min_sep(meas)]):.2f} "
          f"pred_min {min_sep(pred):.2f} events {rows[-1]['events']}")

print()
cfgs = {}
for r in rows:
    cfgs.setdefault(r["cfg"], []).append(r)
for c, rs in cfgs.items():
    over = sum(1 for r in rs if r["e_law"] > 0.020)
    passed = sum(1 for r in rs if r["e_law"] <= 0.010)
    print(f"{c:11s} runs {len(rs)} pass {passed} >0.020 {over} max law {max(r['e_law'] for r in rs):.4f} "
          f"max disc {max(r['e_null'] - r['e_law'] for r in rs):+.4f}")
