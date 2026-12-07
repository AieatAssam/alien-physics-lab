"""Score lab-a round-3 (2026-12-06) runs 001-005 against the mass-aware species-C law.

Rules fixed in labs/lab-a/NOTEBOOK.md (2026-12-06, round 3) before reading the data:
  pass: RMSE/L <= 0.010 per run against the prediction.
  refuted: two or more runs in one config above 0.020.
  discrimination: law-vs-null (null = zero K) >= 0.010 for the config to count as a test.
  window: every predicted pair separation stays in [5.2, 9.0] over the run.

Model: P-0044 integrator (same K table, q_C = -0.5, m_C = 0.42). predict() of P-0044 refuses N > 3,
so this scorer calls its _step integrator directly; the same integrator is used for N = 4 here.
Run: python3 -I out/labs/lab-a/analysis/score_r3_2026-12-06.py
"""
import importlib.util
import json
import math
import os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p44", os.path.join(ROOT, "papers/P-0044/model.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
K_SAVED = m.K_TAB
L = 10.0
CFG = {1: "ABCC_rect_rest", 2: "ABCC_rect_rest", 3: "ABCC_rect_drift", 4: "AC_rest_T10", 5: "AC_rest_T10"}


def run_model(setup, k_tab):
    m.K_TAB = k_tab
    parts = setup["particles"]
    species = [p["species"] for p in parts]
    pos = [[float(p["pos"][0]), float(p["pos"][1])] for p in parts]
    vel = [[float(p["vel"][0]), float(p["vel"][1])] for p in parts]
    dur, dt = float(setup["duration"]), float(setup["sample_dt"])
    n_samp = int(round(dur / dt))
    out = []
    t = 0.0
    for i in range(n_samp + 1):
        target = round(i * dt, 9)
        while t < target - 1e-12:
            h = min(m.H, target - t)
            pos, vel = m._step(pos, vel, species, h)
            t += h
        t = target
        out.append([list(p) for p in pos])
    m.K_TAB = K_SAVED
    return out


def meas_traj(samples):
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
for i in range(1, 6):
    req = json.load(open(os.path.join(ROOT, f"requests/2026-12-06/r3/lab-a/{i:03d}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/2026-12-06/r3/lab-a/{i:03d}.json")))
    setup = req["setup"]
    meas = meas_traj(res["samples"])
    pred = run_model(setup, K_SAVED)
    null = run_model(setup, (0.0,) * 5)
    e_law = rmse_over_L(pred, meas)
    e_null = rmse_over_L(null, meas)
    r = dict(i=i, cfg=CFG[i], T=setup["duration"], N=len(setup["particles"]), e_law=e_law,
             e_null=e_null, disc=e_null - e_law, meas_min=min_sep(meas), pred_min=min_sep(pred),
             n_meas=len(meas), n_pred=len(pred), events=len(res.get("events", [])))
    rows.append(r)
    print(f"{i:03d} {r['cfg']:15s} T={r['T']:<5} N={r['N']} law {e_law:.4f} null {e_null:.4f} "
          f"disc {r['disc']:+.4f} meas_min {r['meas_min']:.3f} pred_min {r['pred_min']:.3f} "
          f"samples {r['n_meas']}/{r['n_pred']} events {r['events']}")

print()
cfgs = {}
for r in rows:
    cfgs.setdefault(r["cfg"], []).append(r)
for c, rs in cfgs.items():
    over = sum(1 for r in rs if r["e_law"] > 0.020)
    passed = sum(1 for r in rs if r["e_law"] <= 0.010)
    disc = min(r["disc"] for r in rs)
    verdict = "REFUTED" if over >= 2 else ("PASS" if passed == len(rs) else "MIXED")
    print(f"{c:15s} runs {len(rs)} pass {passed} >0.020 {over} max law {max(r['e_law'] for r in rs):.4f} "
          f"min disc {disc:+.4f} discriminates {disc >= 0.010} verdict {verdict}")
