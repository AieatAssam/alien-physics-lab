"""Pair-additivity check (lab-a, 2026-12-13). Compares lab-c's triple 2026-12-12/r1/lab-c/003
(A,B,C, speed 0.3, T30) and its isolated-pair controls r3/009 (A,B), r3/010 (B,C), r3/011 (A,C)
against the K-table pair law (diag_bb_window_2026-12-11.py), extended to N bodies by summing pair
forces. Question: does the pair law predict the triple, and do the triple's pair sub-trajectories
match the isolated pairs? Scoring: RMSE/L over all particles, samples up to each window.
Run: python3 -I triple_additivity_2026-12-13.py"""
import json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
L = 10.0; P = 2.5; H = 0.002
R_TAB = [5, 6, 7, 8, 9]; K_TAB = [17.834, 16.617, 15.121, 13.432, 11.624]
Q = {"A": 1.0, "B": 0.5, "C": -0.5}; M = {"A": 1.0, "B": 0.72, "C": 0.42}

def K(r):
    if r <= R_TAB[0]: return K_TAB[0]
    if r >= R_TAB[-1]: return K_TAB[-1]
    for i in range(len(R_TAB) - 1):
        if R_TAB[i] <= r <= R_TAB[i + 1]:
            t = (r - R_TAB[i]) / (R_TAB[i + 1] - R_TAB[i])
            return K_TAB[i] + t * (K_TAB[i + 1] - K_TAB[i])

def accel(pos, sp):
    n = len(pos); a = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j: continue
            dx = pos[j][0] - pos[i][0]; dy = pos[j][1] - pos[i][1]
            r = math.hypot(dx, dy); rr = max(r, 0.5)
            f = Q[sp[i]] * Q[sp[j]] * K(rr) / rr ** P
            a[i][0] += f * dx / r / M[sp[i]]; a[i][1] += f * dy / r / M[sp[i]]
    return a

def step(pos, vel, sp, h):
    n = len(pos)
    add = lambda p, v, s: [[p[i][k] + s * v[i][k] for k in range(2)] for i in range(n)]
    k1v = accel(pos, sp); k1p = vel
    k2v = accel(add(pos, k1p, h / 2), sp); k2p = add(vel, k1v, h / 2)
    k3v = accel(add(pos, k2p, h / 2), sp); k3p = add(vel, k2v, h / 2)
    k4v = accel(add(pos, k3p, h), sp); k4p = add(vel, k3v, h)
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

def run(req):
    parts = req["setup"]["particles"]
    sp = [p["species"] for p in parts]
    pos = [list(map(float, p["pos"])) for p in parts]
    vel = [list(map(float, p["vel"])) for p in parts]
    dur = req["setup"]["duration"]; dt = req["setup"]["sample_dt"]
    out = {0.0: [list(p) for p in pos]}
    t = 0.0; ns = int(round(dur / dt))
    for i in range(1, ns + 1):
        target = round(i * dt, 9)
        while t < target - 1e-12:
            h = min(H, target - t)
            pos, vel = step(pos, vel, sp, h); t += h
        t = target
        out[round(target, 9)] = [list(p) for p in pos]
    return out

def load(rid):
    d, r, lab, n = rid.split("/")
    req = json.load(open(os.path.join(ROOT, f"requests/{d}/{r}/{lab}/{n}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/{d}/{r}/{lab}/{n}.json")))
    meas = {round(s["t"], 9): [p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]}
    return req, meas

def rmse_upto(law, meas, idx, w):
    """RMSE/L of law vs measured for particle indices idx, samples with t <= w."""
    s = c = 0.0
    for t, mm in meas.items():
        if t > w + 1e-9 or t not in law: continue
        for i in idx:
            s += (law[t][i][0] - mm[i][0]) ** 2 + (law[t][i][1] - mm[i][1]) ** 2; c += 2
    return math.sqrt(s / c) / L if c else float("nan")

def report(name, rid, idx_map):
    req, meas = load(rid)
    law = run(req)
    wins = [2, 5, 10, 15, 20, 25, 30]
    print(name, rid, " ".join(f"t<={w}:{rmse_upto(law, meas, range(len(req['setup']['particles'])), w):.4f}" for w in wins))
    return req, meas, law

if __name__ == "__main__":
    tri_req, tri_meas = load("2026-12-12/r1/lab-c/003")
    print("triple species:", [p["species"] for p in tri_req["setup"]["particles"]],
          "init pos:", [p["pos"] for p in tri_req["setup"]["particles"]])
    tri_req_full, tri_meas_full, tri_law = report("TRIPLE pair-law", "2026-12-12/r1/lab-c/003", None)
    # isolated pairs: same positions/velocities as the triple, third particle removed.
    pair_ids = {"009": (0, 1), "010": (1, 2), "011": (0, 2)}
    for n, (i, j) in pair_ids.items():
        rid = f"2026-12-12/r3/lab-c/{n}"
        req, meas = load(rid)
        iso = [p["pos"] for p in req["setup"]["particles"]]
        tri0 = [p["pos"] for p in tri_req["setup"]["particles"]]
        same = all(abs(a - b) < 1e-9 for pa, pb in zip(iso, [tri0[i], tri0[j]]) for a, b in zip(pa, pb))
        print(f"\nisolated {rid} species={[p['species'] for p in req['setup']['particles']]} "
              f"init matches triple particles {i},{j}: {same}")
        law = run(req)
        print("  pair-law vs isolated measured:", " ".join(
            f"t<={w}:{rmse_upto(law, meas, range(2), w):.4f}" for w in [5, 10, 20, 30]))
        # triple's measured pair sub-trajectory vs isolated measured trajectory (pairwise-additivity test)
        s = c = 0.0; maxd = 0.0; first = None
        for t, mm in meas.items():
            if t not in tri_meas_full: continue
            tm = tri_meas_full[t]
            for k, (ia, ib) in enumerate([(i, i), (j, j)]):
                pass
            d = [math.dist(mm[0], tm[i]), math.dist(mm[1], tm[j])]
            for dd in d:
                s += dd * dd; c += 1
            dm = max(d)
            maxd = max(maxd, dm)
            if first is None and dm > 0.2: first = t
        print(f"  triple-measured vs isolated-measured: RMS dist {math.sqrt(s/c):.4f} (units of length), "
              f"max {maxd:.4f}, first t with >0.2 deviation: {first}")
