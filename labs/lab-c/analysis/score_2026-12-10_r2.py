# Score lab-c 2026-12-10 r2 results (research 001-006, review 101-105).
# Usage: python3 score_2026-12-10_r2.py <repo_root>   (needs numpy; do not use -I)
# Research runs: pair-summed P-0036 law (K table to 9, q/m charges, specular walls), tracker RMSE/L.
# Review runs: P-0045 predict() loaded from papers/P-0045/model.py (imports math only), tracker RMSE/L.
# Also reports measured/predicted min separation and the first contact time for each pair.
import json, math, sys, os, itertools, importlib.util
import numpy as np

ROOT = sys.argv[1]
L = 10.0
R_TAB = np.array([5.0, 6.0, 7.0, 8.0, 9.0])
K_TAB = np.array([17.834, 16.617, 15.121, 13.432, 11.624])
Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.0, "B": 0.72, "C": 0.42}
P = 2.5
H = 0.001
DAY, RND, LAB = "2026-12-10", "r2", "lab-c"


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
            f = Q[sp[i]] * Q[sp[j]] * K(max(r, 0.5)) / max(r, 0.5) ** P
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
    out, t = [], 0.0
    for T in times:
        while t < T - 1e-12:
            h = min(H, T - t)
            pos, vel = step(pos, vel, h, sp)
            t += h
        t = T
        out.append(pos.copy())
    return np.array(out)


def load(rid):
    req = json.load(open(os.path.join(ROOT, f"requests/{DAY}/{RND}/{LAB}", rid + ".json")))
    res = json.load(open(os.path.join(ROOT, f"results/{DAY}/{RND}/{LAB}", rid + ".json")))
    return req, res


def pair_report(meas, times, sp):
    n = len(sp)
    for i, j in itertools.combinations(range(n), 2):
        seps = [(t, math.dist(meas[k, i], meas[k, j])) for k, t in enumerate(times)]
        minsep = min(x for _, x in seps)
        tmin = min(seps, key=lambda z: z[1])[0]
        tc = next((t for t, x in seps if x < 0.5), None)
        post = "no contact (<0.5)"
        if tc is not None:
            tmax, smax = max([(t, x) for t, x in seps if t >= tc], key=lambda z: z[1])
            post = f"contact t={tc:.2f}, post-contact max sep {smax:.2f} at t={tmax:.2f}"
        print(f"   {sp[i]}{i}-{sp[j]}{j}: init={seps[0][1]:.3f} min={minsep:.3f} at t={tmin:.2f}; {post}; end={seps[-1][1]:.2f}")


def research(rid):
    req, res = load(rid)
    setup = req["setup"]
    sp = [p["species"] for p in setup["particles"]]
    samples = res["samples"]
    times = [s["t"] for s in samples]
    n = len(sp)
    meas = np.array([[q["pos"] for q in sorted(s["particles"], key=lambda q: q["id"])] for s in samples])
    print(f"== {req['request_id']} [{req['account']}] species={''.join(sp)} n={n} T={setup['duration']} "
          f"dt={setup['sample_dt']} samples={len(samples)} cost={res['cost']} events={len(res.get('events', []))}")
    print(f"   purpose: {req['purpose'][:150]}")
    pair_report(meas, times, sp)
    pred = predict_path(setup, times)
    err = pred - meas
    mask = np.array(times) <= 4.0 + 1e-9
    print(f"   P-0036 pair-summed law: RMSE/L all t={math.sqrt(np.mean(err**2))/L:.4f}  t<=4 {math.sqrt(np.mean(err[mask]**2))/L:.4f}")
    for tc_ in [1.0, 2.0, 3.0, 4.0, 6.0, 8.0, 10.0]:
        if tc_ > setup["duration"] + 1e-9:
            break
        k = min(range(len(times)), key=lambda k: abs(times[k] - tc_))
        print(f"     t={times[k]:5.2f} RMSE/L={math.sqrt(np.mean(err[k]**2))/L:.4f}")
    pred_min = min(min(math.dist(pred[k, i], pred[k, j]) for k in range(len(times)))
                   for i, j in itertools.combinations(range(n), 2))
    print(f"   predicted min pair sep (any pair, any time) = {pred_min:.3f}")


def review(rid):
    req, res = load(rid)
    setup = req["setup"]
    spec = importlib.util.spec_from_file_location("p45", os.path.join(ROOT, "papers/P-0045/model.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    samples = res["samples"]
    times = [s["t"] for s in samples]
    sp = [p["species"] for p in setup["particles"]]
    meas = np.array([[q["pos"] for q in sorted(s["particles"], key=lambda q: q["id"])] for s in samples])
    pred_samples = mod.predict(setup)
    pred = np.array([[q["pos"] for q in sorted(s["particles"], key=lambda q: q["id"])] for s in pred_samples])
    assert pred.shape == meas.shape, (pred.shape, meas.shape)
    err = pred - meas
    r0 = math.dist(setup["particles"][0]["pos"], setup["particles"][1]["pos"])
    print(f"== {res['request_id']} [review, cites P-0045] r0={r0:.3f} T={setup['duration']} cost={res['cost']}")
    print(f"   purpose: {req['purpose'][:150]}")
    pair_report(meas, times, sp)
    rmse = math.sqrt(np.mean(err**2)) / L
    print(f"   P-0045 predict() RMSE/L = {rmse:.4f}  (bar 3 x 0.007 = 0.021)")
    for tc_ in [2.0, 5.0, 10.0, 15.0, 20.0, 25.0, 30.0]:
        k = min(range(len(times)), key=lambda k: abs(times[k] - tc_))
        print(f"     t={times[k]:5.2f} RMSE/L={math.sqrt(np.mean(err[k]**2))/L:.4f}  "
              f"meas sep={math.dist(meas[k,0],meas[k,1]):.3f} pred sep={math.dist(pred[k,0],pred[k,1]):.3f}")
    # Pre-registered falsifier check: first time the pair-summed error exceeds 0.021
    k1 = next((k for k in range(len(times)) if math.sqrt(np.mean(err[k]**2))/L > 0.021), None)
    print(f"   first t with RMSE/L > 0.021: {'none' if k1 is None else f'{times[k1]:.2f}'}")
    print(f"   coordinates outside box: {int(np.sum((meas < -0.1) | (meas > L + 0.1)))}")
    return rmse


if __name__ == "__main__":
    print("#### research, 2026-12-10 r2 lab-c 001-006")
    for rid in ["001", "002", "003", "004", "005", "006"]:
        research(rid)
    print("\n#### review runs, 2026-12-10 r2 lab-c 101-105 (P-0045)")
    rm = {}
    for rid in ["101", "102", "103", "104", "105"]:
        rm[rid] = review(rid)
    print("\nSUMMARY P-0045 RMSE/L:", {k: round(v, 4) for k, v in rm.items()})
    print("runs above 0.021:", sum(v > 0.021 for v in rm.values()), "of", len(rm))
