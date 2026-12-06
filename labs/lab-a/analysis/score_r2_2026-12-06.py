"""Score lab-a round-2 (2026-12-06) runs 001-011 against the mass-aware law with species C.

Pre-registered in labs/lab-a/analysis/make_2026-12-06_r2.py (before data):
  pass: RMSE/L <= 0.010 per run against the mass-aware prediction.
  refuted: two or more runs in one config above 0.020.
  discrimination: law-vs-null (null = zero K) >= 0.010 for the config to count as a test.
Model: P-0043 predict() with q_C = -0.5 and m_C = 0.42 added (same K table).
Metric: RMSE over particles and samples of position difference, divided by L = 10.
Run: python3 -I out/labs/lab-a/analysis/score_r2_2026-12-06.py
"""
import importlib.util
import json
import math
import os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p43", os.path.join(ROOT, "papers/P-0043/model.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.Q["C"] = -0.5
m.M["C"] = 0.42
K_SAVED = m.K_TAB
L = 10.0

CFG = {1: "AC_rest", 2: "AC_rest", 3: "AC_rest", 4: "CC_rest", 5: "CC_rest",
       6: "BC_rest", 7: "BC_rest", 8: "ABC_trio", 9: "ABC_trio",
       10: "AC_comove", 11: "AC_comove"}


def traj(samples):
    ss = sorted(samples, key=lambda s: s["t"])
    return [[p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in ss]


def rmse_over_L(pred, meas):
    s, n = 0.0, 0
    for pp, mm in zip(pred, meas):
        for a, b in zip(pp, mm):
            s += (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
            n += 2
    return math.sqrt(s / n) / L


def min_sep(tr):
    best = 1e9
    for pp in tr:
        for i in range(len(pp)):
            for j in range(i + 1, len(pp)):
                best = min(best, math.dist(pp[i], pp[j]))
    return best


rows = []
for i in range(1, 12):
    req = json.load(open(os.path.join(ROOT, f"requests/2026-12-06/r2/lab-a/{i:03d}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/2026-12-06/r2/lab-a/{i:03d}.json")))
    setup = req["setup"]
    meas = traj(res["samples"])
    m.K_TAB = K_SAVED
    pred = traj(m.predict(setup))
    assert len(pred) == len(meas), (i, len(pred), len(meas))
    e_law = rmse_over_L(pred, meas)
    m.K_TAB = (0.0,) * 5
    null = traj(m.predict(setup))
    m.K_TAB = K_SAVED
    e_null = rmse_over_L(null, meas)
    rows.append(dict(i=i, cfg=CFG[i], T=setup["duration"], N=len(setup["particles"]), e_law=e_law,
                     e_null=e_null, disc=e_null - e_law, meas_min=min_sep(meas), pred_min=min_sep(pred),
                     status=res.get("status"), events=len(res.get("events", [])), cost=res.get("cost")))
    r = rows[-1]
    print(f"{i:03d} {r['cfg']:10s} T={r['T']:<4} N={r['N']} law {e_law:.4f} null {e_null:.4f} "
          f"disc {r['disc']:+.4f} meas_min {r['meas_min']:.3f} pred_min {r['pred_min']:.3f} "
          f"events {r['events']} status {r['status']}")

print()
cfgs = {}
for r in rows:
    cfgs.setdefault(r["cfg"], []).append(r)
for c, rs in cfgs.items():
    over = sum(1 for r in rs if r["e_law"] > 0.020)
    passed = sum(1 for r in rs if r["e_law"] <= 0.010)
    disc = min(r["disc"] for r in rs)
    verdict = ("REFUTED" if over >= 2 else "PASS" if passed == len(rs) else "MIXED")
    print(f"{c:10s} runs {len(rs)} pass {passed} >0.020 {over} max law {max(r['e_law'] for r in rs):.4f} "
          f"min disc {disc:+.4f} discriminates {disc >= 0.010} verdict {verdict}")
