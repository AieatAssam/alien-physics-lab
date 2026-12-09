"""Diagnose A-A T=30 failure (2026-12-08 r3 007-008): RMSE vs time and best K scale (P-0044 integrator)."""
import importlib.util, json, math, os, sys
sys.argv = sys.argv[:1]
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p44", os.path.join(ROOT, "papers/P-0044/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
K0 = m.K_TAB
L = 10.0

def traj(setup, scale):
    m.K_TAB = tuple(k * scale for k in K0)
    parts = setup["particles"]; sp = [p["species"] for p in parts]
    pos = [list(map(float, p["pos"])) for p in parts]; vel = [list(map(float, p["vel"])) for p in parts]
    dt = float(setup["sample_dt"]); n = int(round(float(setup["duration"]) / dt))
    out = [[list(p) for p in pos]]; t = 0.0
    for i in range(1, n + 1):
        tg = round(i * dt, 9)
        while t < tg - 1e-12:
            h = min(m.H, tg - t); pos, vel = m._step(pos, vel, sp, h); t += h
        out.append([list(p) for p in pos])
    m.K_TAB = K0
    return out

def meas(res):
    ss = sorted(res["samples"], key=lambda s: s["t"])
    return [[p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in ss]

def err(pred, mm, k0=0, k1=None):
    k1 = len(mm) if k1 is None else k1
    s = n = 0
    for pp, q in zip(pred[k0:k1], mm[k0:k1]):
        for a, b in zip(pp, q):
            s += (a[0]-b[0])**2 + (a[1]-b[1])**2; n += 2
    return math.sqrt(s/n)/L

for rnd_i in (7, 5):
    req = json.load(open(f"{ROOT}/requests/2026-12-08/r3/lab-a/{rnd_i:03d}.json"))
    res = json.load(open(f"{ROOT}/results/2026-12-08/r3/lab-a/{rnd_i:03d}.json"))
    mm = meas(res)
    p1 = traj(req["setup"], 1.0)
    print(f"--- req {rnd_i:03d} initial sep {math.dist(req['setup']['particles'][0]['pos'], req['setup']['particles'][1]['pos']):.3f}")
    print("RMSE/L by window (law K):", [round(err(p1, mm, a, a+100), 4) for a in range(0, 600, 100)])
    best = None
    for s in [0.95 + 0.005*i for i in range(21)]:
        e = err(traj(req["setup"], s), mm)
        if best is None or e < best[1]: best = (s, e)
        print(f"  scale {s:.3f} full RMSE/L {e:.4f}") if abs(s-1) < 0.011 or s in (0.95, 1.05) else None
    print("best scale", best)
