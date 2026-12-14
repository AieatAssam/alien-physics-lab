"""Lab-a scoring, round 3 (2026-12-14). Scores 2026-12-14/r2/lab-a 001-007 and 2026-12-13/r3/lab-keystone/001
against (a) the P-0049 predict() integrator (review runs 005-007, A-C 003/004 with domain check bypassed),
(b) the same-species scaled K-table law for A-A 001/002 (pre-registered reading, scale s on A-A force),
(c) the N-body pair-sum integrator for Keystone's 8-particle run.
Metric: RMSE over particles and samples divided by L=10, windows t<=5, <=10, <=20, <=30.
Run: python3 -I score_round2_2026-12-14_r3.py"""
import json, math, os, importlib.util
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
L = 10.0
R_TAB = [5, 6, 7, 8, 9]; K_TAB = [17.834, 16.617, 15.121, 13.432, 11.624]
Q = {"A": 1.0, "B": 0.5, "C": -0.5}; M = {"A": 1.0, "B": 0.72, "C": 0.42}
P = 2.5; H = 0.002

def load_mod(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def K(r):
    if r <= R_TAB[0]: return K_TAB[0]
    if r >= R_TAB[-1]: return K_TAB[-1]
    for i in range(len(R_TAB) - 1):
        if R_TAB[i] <= r <= R_TAB[i + 1]:
            t = (r - R_TAB[i]) / (R_TAB[i + 1] - R_TAB[i])
            return K_TAB[i] + t * (K_TAB[i + 1] - K_TAB[i])

def accel(pos, sp, sAA=1.0):
    n = len(pos); a = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j: continue
            dx = pos[j][0] - pos[i][0]; dy = pos[j][1] - pos[i][1]
            r = math.hypot(dx, dy); rr = max(r, 0.5)
            f = Q[sp[i]] * Q[sp[j]] * K(rr) / rr ** P
            if sp[i] == "A" and sp[j] == "A": f *= sAA
            a[i][0] += f * dx / r / M[sp[i]]; a[i][1] += f * dy / r / M[sp[i]]
    return a

def step(pos, vel, sp, h, sAA):
    n = len(pos)
    add = lambda p, v, s: [[p[i][k] + s * v[i][k] for k in range(2)] for i in range(n)]
    k1v = accel(pos, sp, sAA); k1p = vel
    k2v = accel(add(pos, k1p, h / 2), sp, sAA); k2p = add(vel, k1v, h / 2)
    k3v = accel(add(pos, k2p, h / 2), sp, sAA); k3p = add(vel, k2v, h / 2)
    k4v = accel(add(pos, k3p, h), sp, sAA); k4p = add(vel, k3v, h)
    np_, nv = [], []
    for i in range(n):
        pp, vv = [0.0, 0.0], [0.0, 0.0]
        for k in range(2):
            pp[k] = pos[i][k] + h / 6 * (k1p[i][k] + 2 * k2p[i][k] + 2 * k3p[i][k] + k4p[i][k])
            vv[k] = vel[i][k] + h / 6 * (k1v[i][k] + 2 * k2v[i][k] + 2 * k3v[i][k] + k4v[i][k])
            if pp[k] < 0: pp[k], vv[k] = -pp[k], -vv[k]
            elif pp[k] > L: pp[k], vv[k] = 2 * L - pp[k], -vv[k]
        np_.append(pp); nv.append(vv)
    return np_, nv

def run_nbody(req, sAA=1.0):
    parts = req["setup"]["particles"]
    sp = [p["species"] for p in parts]
    pos = [list(map(float, p["pos"])) for p in parts]
    vel = [list(map(float, p["vel"])) for p in parts]
    dur = req["setup"]["duration"]; dt = req["setup"]["sample_dt"]
    out = {0.0: [list(p) for p in pos]}; t = 0.0
    for i in range(1, int(round(dur / dt)) + 1):
        target = round(i * dt, 9)
        while t < target - 1e-12:
            h = min(H, target - t); pos, vel = step(pos, vel, sp, h, sAA); t += h
        t = target; out[round(target, 9)] = [list(p) for p in pos]
    return out

def load(rid):
    d, r, lab, n = rid.split("/")
    req = json.load(open(os.path.join(ROOT, f"requests/{d}/{r}/{lab}/{n}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/{d}/{r}/{lab}/{n}.json")))
    meas = {round(s["t"], 9): [p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]}
    return req, meas

def windows(law, meas, n, wins=(5, 10, 20, 30)):
    out = []
    for w in wins:
        s = c = 0.0
        for t, mm in meas.items():
            if t > w + 1e-9 or t not in law: continue
            for i in range(n):
                s += (law[t][i][0] - mm[i][0]) ** 2 + (law[t][i][1] - mm[i][1]) ** 2; c += 2
        out.append(math.sqrt(s / c) / L if c else float("nan"))
    return out

def fmt(v): return " ".join(f"t<={w}:{x:.4f}" for w, x in zip((5, 10, 20, 30), v))

def pair_sep(meas):
    seps = [math.dist(mm[0], mm[1]) for mm in meas.values()]
    return min(seps), max(seps)

if __name__ == "__main__":
    p49 = load_mod(os.path.join(ROOT, "papers/P-0049/model.py"), "p49")
    def p49_run(req):
        # P-0049 integrator; domain check bypassed for the A-C r0 8 test (003/004), same law as predict().
        parts = req["setup"]["particles"]
        sp = [q["species"] for q in parts]
        pos = [list(map(float, q["pos"])) for q in parts]; vel = [list(map(float, q["vel"])) for q in parts]
        dur = req["setup"]["duration"]; dt = req["setup"]["sample_dt"]
        out = {0.0: [list(p) for p in pos]}; t = 0.0
        for i in range(1, int(round(dur / dt)) + 1):
            target = round(i * dt, 9)
            while t < target - 1e-12:
                h = min(p49.H, target - t); pos, vel = p49._step(pos, vel, sp, h); t += h
            t = target; out[round(target, 9)] = [list(p) for p in pos]
        return out

    print("== A-A circular r0 5.0 (grant design), pre-registered reading")
    for rid in ["2026-12-14/r2/lab-a/001", "2026-12-14/r2/lab-a/002"]:
        req, meas = load(rid)
        for s in (1.00, 0.99):
            law = run_nbody(req, sAA=s)
            print(rid, f"s={s:.2f}", fmt(windows(law, meas, 2)))
        print("  measured sep min/max:", tuple(round(x, 3) for x in pair_sep(meas)))

    print("\n== A-C at r0 8.0 at rest, T10 (P-0049 law, outside its stated range)")
    for rid in ["2026-12-14/r2/lab-a/003", "2026-12-14/r2/lab-a/004"]:
        req, meas = load(rid)
        law = p49_run(req)
        print(rid, fmt(windows(law, meas, 2, wins=(5, 10))), " sep meas min/max:", tuple(round(x, 3) for x in pair_sep(meas)))

    print("\n== P-0049 review runs (in domain, r0 4.5)")
    for rid in ["2026-12-14/r2/lab-a/005", "2026-12-14/r2/lab-a/006", "2026-12-14/r2/lab-a/007"]:
        req, meas = load(rid)
        samples = p49.predict(req["setup"])
        law = {round(s["t"], 9): [q["pos"] for q in s["particles"]] for s in samples}
        print(rid, fmt(windows(law, meas, 2)), " sep meas min/max:", tuple(round(x, 3) for x in pair_sep(meas)))

    print("\n== Keystone 2026-12-13 r3 001 (8 mixed, N-body pair-sum law), falsifier RMSE/L>0.02 at t<=5")
    req, meas = load("2026-12-13/r3/lab-keystone/001")
    law = run_nbody(req)
    n = len(req["setup"]["particles"])
    ts = sorted(t for t in meas if t in law)
    # per-time error to find first failing time and worst particle
    first = None
    for t in ts:
        if t > 5 + 1e-9: break
        for i in range(n):
            e = math.dist(law[t][i], meas[t][i]) / L
            if e > 0.02 and first is None: first = (t, i, round(e, 4))
    print("  windows (t<=5,10,20,30):", fmt(windows(law, meas, n)))
    print("  first sample with per-particle error > 0.02 (t, particle, err/L):", first)
    worst = max(((math.dist(law[t][i], meas[t][i]) / L, t, i) for t in ts for i in range(n)))
    print("  worst per-particle error/L over run:", tuple(round(x, 4) if isinstance(x, float) else x for x in worst))
