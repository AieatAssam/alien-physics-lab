"""Score lab-a round-3 (2026-12-08) runs 001-014 against the P-0044 law (law vs zero-K null).
Pre-registered rule (NOTEBOOK Round 3 section, fixed before data):
  pass if law RMSE/L <= 0.010 over the full duration AND null - law >= 0.010.
  Trios (001-004) also report whether the measured min pair separation stays >= 5 for the whole run.
Run: python3 -I labs/lab-a/analysis/score_r3_2026-12-08.py  (prints nothing and skips a run whose result is absent)
Note: untested against real results at time of writing. Check the first run against its design screen
(make_r3_2026-12-08.py) before trusting the output.
"""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p44", os.path.join(ROOT, "papers/P-0044/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
K_SAVED = m.K_TAB; L = 10.0

def run_model(setup, k_tab):
    m.K_TAB = k_tab
    species = [p["species"] for p in setup["particles"]]
    pos = [list(map(float, p["pos"])) for p in setup["particles"]]
    vel = [list(map(float, p["vel"])) for p in setup["particles"]]
    dur, dt = float(setup["duration"]), float(setup["sample_dt"])
    n = int(round(dur / dt)); out = []; t = 0.0
    for i in range(n + 1):
        target = round(i * dt, 9)
        while t < target - 1e-12:
            h = min(m.H, target - t); pos, vel = m._step(pos, vel, species, h); t += h
        t = target
        out.append([list(p) for p in pos])
    m.K_TAB = K_SAVED
    return out

def rmse_over_L(pred, meas):
    s, k = 0.0, 0
    for pp, mm in zip(pred, meas):
        for a, b in zip(pp, mm):
            s += (a[0]-b[0])**2 + (a[1]-b[1])**2; k += 2
    return math.sqrt(s / k) / L

for i in range(1, 15):
    rp = os.path.join(ROOT, f"requests/2026-12-08/r3/lab-a/{i:03d}.json")
    up = os.path.join(ROOT, f"results/2026-12-08/r3/lab-a/{i:03d}.json")
    if not (os.path.exists(rp) and os.path.exists(up)):
        continue
    req = json.load(open(rp)); res = json.load(open(up))
    setup = req["setup"]
    meas = [[p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])]
            for s in sorted(res["samples"], key=lambda s: s["t"])]
    pred = run_model(setup, K_SAVED); null = run_model(setup, (0.0,)*5)
    el, en = rmse_over_L(pred, meas), rmse_over_L(null, meas)
    mins = min(math.dist(p[a], p[b]) for p in meas for a in range(len(p)) for b in range(a+1, len(p)))
    verdict = "PASS" if (el <= 0.010 and en - el >= 0.010) else "FAIL"
    print(f"{i:03d} {req['purpose'][:40]:40s} law {el:.4f} null {en:.4f} meas-min-sep {mins:.3f} events {len(res.get('events', []))} {verdict}")
