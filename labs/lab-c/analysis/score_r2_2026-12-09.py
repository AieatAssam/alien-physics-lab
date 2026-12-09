# Score round-2 (2026-12-09) lab-c requests 001-006 against their pre-registered predictions.
# Usage: python3 -I score_r2_2026-12-09.py <repo_root>
# Computes: per-pair min separation, first contact (sep < 0.5), post-contact max, box violations,
# and the pair-summed P-0036 law (charges q, masses m, K table, specular walls) predicted from the
# request's own initial conditions. RMSE/L is over all coordinates, measured vs predicted, tracker only.
import json, math, sys, os, itertools
import numpy as np

ROOT = sys.argv[1]
L = 10.0
R_TAB = np.array([5.0, 6.0, 7.0, 8.0, 9.0])
K_TAB = np.array([17.834, 16.617, 15.121, 13.432, 11.624])
Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.0, "B": 0.72, "C": 0.42}
P = 2.5
H = 0.001

def K(r):
    return float(np.interp(r, R_TAB, K_TAB))

def accel(pos, sp):
    n = len(sp)
    acc = np.zeros_like(pos)
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            d = pos[j] - pos[i]
            r = math.hypot(d[0], d[1])
            f = Q[sp[i]] * Q[sp[j]] * K(r) / r ** P  # attractive if positive
            acc[i] += f * d / r / M[sp[i]]
    return acc

def step(pos, vel, h, sp):
    k1x, k1v = vel, accel(pos, sp)
    x2, v2 = pos + h/2*k1x, vel + h/2*k1v
    k2x, k2v = v2, accel(x2, sp)
    x3, v3 = pos + h/2*k2x, vel + h/2*k2v
    k3x, k3v = v3, accel(x3, sp)
    x4, v4 = pos + h*k3x, vel + h*k3v
    k4x, k4v = v4, accel(x4, sp)
    pos = pos + h/6*(k1x + 2*k2x + 2*k3x + k4x)
    vel = vel + h/6*(k1v + 2*k2v + 2*k3v + k4v)
    for i in range(pos.shape[0]):
        for k in range(2):
            if pos[i, k] < 0.0:
                pos[i, k] = -pos[i, k]; vel[i, k] = -vel[i, k]
            elif pos[i, k] > L:
                pos[i, k] = 2*L - pos[i, k]; vel[i, k] = -vel[i, k]
    return pos, vel

def predict_path(setup, times):
    sp = [p["species"] for p in setup["particles"]]
    pos = np.array([p["pos"] for p in setup["particles"]], float)
    vel = np.array([p["vel"] for p in setup["particles"]], float)
    out = []
    t = 0.0
    for T in times:
        while t < T - 1e-12:
            h = min(H, T - t)
            pos, vel = step(pos, vel, h, sp)
            t += h
        t = T
        out.append(pos.copy())
    return np.array(out)

def load(rid):
    req = json.load(open(os.path.join(ROOT, "requests/2026-12-09/r2/lab-c", rid + ".json")))
    res = json.load(open(os.path.join(ROOT, "results/2026-12-09/r2/lab-c", rid + ".json")))
    return req, res

for rid in ["001", "002", "003", "004", "005", "006"]:
    req, res = load(rid)
    setup = req["setup"]
    sp = [p["species"] for p in setup["particles"]]
    samples = res["samples"]
    times = [s["t"] for s in samples]
    n = len(sp)
    meas = np.array([[q["pos"] for q in sorted(s["particles"], key=lambda q: q["id"])] for s in samples])
    print(f"== {req['request_id']} species={''.join(sp)} n={n} T={setup['duration']} dt={setup['sample_dt']} samples={len(samples)} cost={res['cost']} events={len(res.get('events', []))} budget_left={res['budget_remaining']}")
    print(f"   purpose: {req['purpose'][:160]}...")
    for i, j in itertools.combinations(range(n), 2):
        seps = [(t, math.dist(meas[k, i], meas[k, j])) for k, t in enumerate(times)]
        init = seps[0][1]
        minsep = min(x for _, x in seps)
        tc = next((t for t, x in seps if x < 0.5), None)
        if tc is None:
            post = "no contact"
        else:
            post_vals = [(t, x) for t, x in seps if t >= tc]
            tmax, smax = max(post_vals, key=lambda z: z[1])
            post = f"contact_t={tc:.2f} post_max_sep={smax:.2f} at t={tmax:.2f}"
        print(f"   {sp[i]}{i}-{sp[j]}{j}: init={init:.2f} min={minsep:.3f} {post} end={seps[-1][1]:.2f}")
    xs = meas.reshape(-1)
    viol = int(np.sum((meas < -0.1) | (meas > L + 0.1)))
    print(f"   coordinates outside [-0.1, 10.1]: {viol}")
    pred = predict_path(setup, times)
    err = pred - meas
    rmse_all = math.sqrt(np.mean(err**2)) / L
    mask = np.array(times) <= 4.0 + 1e-9
    rmse_4 = math.sqrt(np.mean(err[mask]**2)) / L
    print(f"   pair-summed P-0036 law: RMSE/L all t={rmse_all:.4f}  t<=4 {rmse_4:.4f}")
    # time-resolved RMSE/L at a few checkpoints
    for tc_ in [1.0, 2.0, 3.0, 4.0, setup['duration']]:
        k = min(range(len(times)), key=lambda k: abs(times[k]-tc_))
        e = math.sqrt(np.mean(err[k]**2)) / L
        print(f"     t={times[k]:5.2f} RMSE/L={e:.4f}")
    # pre-contact window: first time any pair is within 0.5
    tcon = None
    for k, t in enumerate(times):
        if any(math.dist(meas[k, i], meas[k, j]) < 0.5 for i, j in itertools.combinations(range(n), 2)):
            tcon = t; break
    kc = max(0, [k for k, t in enumerate(times) if tcon is None or t < tcon][-1])
    if tcon is not None:
        print(f"   any-pair contact (<0.5) first at t={tcon:.2f}; pre-contact RMSE/L (t<tcon)={math.sqrt(np.mean(err[:kc+1]**2))/L:.4f}")
    k1 = next((k for k in range(len(times)) if math.sqrt(np.mean(err[k]**2))/L > 0.02), None)
    if k1 is not None:
        print(f"   first t with RMSE/L > 0.02: t={times[k1]:.2f}")
    # per particle max error for t<=4
    per = np.sqrt(np.mean(err[mask]**2, axis=(0, 2)))
    print("   per-particle RMSE (t<=4, abs units):", ", ".join(f"{sp[i]}{i}={per[i]:.3f}" for i in range(n)))
