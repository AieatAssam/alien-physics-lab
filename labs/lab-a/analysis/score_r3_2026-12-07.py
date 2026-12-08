"""Score lab-a round-3 (2026-12-07) orbit runs 001-013 with the P-0044 integrator.

Rules (from NOTEBOOK 2026-12-07 round 3, fixed before reading):
  pass: RMSE/L <= 0.010; refuted if two or more runs in a config > 0.020;
  discrimination: law-vs-null >= 0.010; window: predicted pair sep in [5.2, 9.0] over run.
013 is description only.
Run: python3 -I out/labs/lab-a/analysis/score_r3_2026-12-07.py
"""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p44", os.path.join(ROOT, "papers/P-0044/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
K_SAVED = m.K_TAB
L = 10.0
CFG = {1:"ORB_AB_circ",2:"ORB_AB_circ",3:"ORB_BB_circ",4:"ORB_BB_circ",5:"ORB_CC_circ",6:"ORB_CC_circ",
       7:"ORB_AB_ecc",8:"ORB_AB_ecc",9:"ORB_BB_ecc",10:"ORB_BB_ecc",11:"ORB_CC_ecc",12:"ORB_CC_ecc",13:"PROBE_AB_closing"}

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

def sep_range(tr):
    lo, hi = 1e9, 0.0
    for pp in tr:
        d = math.dist(pp[0], pp[1]); lo = min(lo, d); hi = max(hi, d)
    return lo, hi

for i in range(1, 14):
    req = json.load(open(os.path.join(ROOT, f"requests/2026-12-07/r3/lab-a/{i:03d}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/2026-12-07/r3/lab-a/{i:03d}.json")))
    setup = req["setup"]
    meas = meas_traj(res["samples"])
    pred = run_model(setup, K_SAVED)
    null = run_model(setup, (0.0,)*5)
    e_law, e_null = rmse_over_L(pred, meas), rmse_over_L(null, meas)
    mlo, mhi = sep_range(meas); plo, phi = sep_range(pred)
    print(f"{i:03d} {CFG[i]:18s} events={len(res.get('events',[]))} law={e_law:.4f} null={e_null:.4f} "
          f"disc={e_null-e_law:+.4f} pred_sep=[{plo:.2f},{phi:.2f}] meas_sep=[{mlo:.2f},{mhi:.2f}] "
          f"budget={res.get('budget_remaining')} cost={res.get('cost')}")
