"""Score lab-a 2026-12-08 round-1 runs 001 (AB_circ_T30) and 002 (probe repeat of 2026-12-07 r3 013).

Rules fixed before data (see NOTEBOOK 2026-12-08 plan):
  001 pass: RMSE/L <= 0.010 over T=30 and null (zero K) differs by >= 0.010.
  002: compare against 2026-12-07 r3 013 (law RMSE/L 0.0094, min measured sep 0.18).
Predicted-model window check: predicted separation kept in [5.2, 9.0] is NOT required here
(the model is only claimed for separations >= 5.2); we report it.
Run: python3 -I out/labs/lab-a/analysis/score_r1_2026-12-08.py
"""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p44", os.path.join(ROOT, "papers/P-0044/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
K_SAVED = m.K_TAB
L = 10.0

def run_model(setup, k_tab):
    m.K_TAB = k_tab
    parts = setup["particles"]
    species = [p["species"] for p in parts]
    pos = [[float(p["pos"][0]), float(p["pos"][1])] for p in parts]
    vel = [[float(p["vel"][0]), float(p["vel"][1])] for p in parts]
    dur, dt = float(setup["duration"]), float(setup["sample_dt"])
    n = int(round(dur / dt)); out = []; t = 0.0
    for i in range(n + 1):
        target = round(i * dt, 9)
        while t < target - 1e-12:
            h = min(m.H, target - t)
            pos, vel = m._step(pos, vel, species, h); t += h
        t = target
        out.append([list(p) for p in pos])
    m.K_TAB = K_SAVED
    return out

def meas_traj(samples):
    ss = sorted(samples, key=lambda s: s["t"])
    return [[p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in ss]

def rmse_over_L(pred, meas):
    s, k = 0.0, 0
    for pp, mm in zip(pred, meas):
        for a, b in zip(pp, mm):
            s += (a[0]-b[0])**2 + (a[1]-b[1])**2; k += 2
    return math.sqrt(s / k) / L

def sep_series(tr):
    return [math.dist(pp[0], pp[1]) for pp in tr]

def report(i, label):
    req = json.load(open(os.path.join(ROOT, f"requests/2026-12-08/r1/lab-a/{i:03d}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/2026-12-08/r1/lab-a/{i:03d}.json")))
    setup = req["setup"]
    meas = meas_traj(res["samples"])
    pred = run_model(setup, K_SAVED)
    null = run_model(setup, (0.0,)*5)
    e_law, e_null = rmse_over_L(pred, meas), rmse_over_L(null, meas)
    ms = sep_series(meas); ps = sep_series(pred)
    print(f"{label} req {i:03d}: events={len(res.get('events',[]))} cost={res.get('cost')} budget_left={res.get('budget_remaining')}")
    print(f"  law RMSE/L={e_law:.4f} null={e_null:.4f} disc={e_null-e_law:+.4f}")
    print(f"  meas sep [{min(ms):.3f},{max(ms):.3f}] pred sep [{min(ps):.3f},{max(ps):.3f}]")
    # error vs time, in 5 windows
    n = len(pred); seg = max(1, n // 6)
    for k in range(0, n, seg):
        sl = slice(k, min(n, k + seg))
        s, c = 0.0, 0
        for pp, mm in zip(pred[sl], meas[sl]):
            for a, b in zip(pp, mm):
                s += (a[0]-b[0])**2 + (a[1]-b[1])**2; c += 2
        t0 = k * float(setup["sample_dt"]); t1 = (sl.stop - 1) * float(setup["sample_dt"])
        print(f"    t {t0:6.2f}-{t1:6.2f}: RMSE/L={math.sqrt(s/c)/L:.4f}")
    return e_law, e_null

report(1, "AB_circ_T30")
report(2, "probe_repeat")
# reference: 2026-12-07 r3 013 law error and separation range (from notebook)
print("reference 2026-12-07 r3 013: law 0.0094, null 0.068, meas min sep 0.18")
