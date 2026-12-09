"""Score lab-a round-3 (2026-12-08) runs 001-014 against the P-0044 integrator.

Pre-registered rule (labs/lab-a/NOTEBOOK.md, 2026-12-08, fixed before data):
  pass per run: law RMSE/L <= 0.010 over the full duration AND (null - law) >= 0.010,
  null = same integrator with K = 0. Repeats scored separately; a config passes only if both pass.
  Trios/squares: also report measured min pair separation.
Calibration check first: 2026-12-08 r2 001-002 (A-B circular T=30), expected whole-run RMSE/L ~0.008-0.009.
Run: python3 -I out/labs/lab-a/analysis/score_r3_2026-12-08.py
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


def score(day, rnd, idxs, label):
    print(f"== {label}")
    for i in idxs:
        req = json.load(open(os.path.join(ROOT, f"requests/{day}/r{rnd}/lab-a/{i:03d}.json")))
        res = json.load(open(os.path.join(ROOT, f"results/{day}/r{rnd}/lab-a/{i:03d}.json")))
        setup = req["setup"]
        meas = meas_traj(res["samples"])
        pred = run_model(setup, K_SAVED)
        null = run_model(setup, (0.0,) * 5)
        e_law, e_null = rmse_over_L(pred, meas), rmse_over_L(null, meas)
        # windowed late-time error (last 5 units)
        k0 = max(0, len(meas) - int(round(5.0 / float(setup["sample_dt"]))))
        e_late = rmse_over_L(pred[k0:], meas[k0:])
        ok = e_law <= 0.010 and (e_null - e_law) >= 0.010
        print(f"{day} r{rnd} {i:03d} {req['purpose'][:28]:28s} N={len(setup['particles'])} T={setup['duration']:<5} "
              f"law {e_law:.4f} late5 {e_late:.4f} null {e_null:.4f} disc {e_null-e_law:+.4f} "
              f"meas_min {min_sep(meas):.3f} pred_min {min_sep(pred):.3f} n={len(meas)}/{len(pred)} "
              f"ev={len(res.get('events', []))} {'PASS' if ok else 'FAIL'}")


score("2026-12-08", 2, [1, 2], "calibration: known case")
score("2026-12-08", 1, [1, 2], "round-1 check")
score("2026-12-08", 3, range(1, 15), "round-3 pre-registered")
