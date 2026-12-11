"""Windowed error and separation diagnostics for B-B runs (lab-a). Run: python3 -I this.py <rid> ...
Reports, per run: law RMSE/L over time windows, measured vs law separation at sample times, first time measured sep < 5."""
import json, math, os, sys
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
    a = [[0.0, 0.0], [0.0, 0.0]]
    dx = pos[1][0] - pos[0][0]; dy = pos[1][1] - pos[0][1]
    r = math.hypot(dx, dy); rr = max(r, 0.5)
    f = Q[sp[0]] * Q[sp[1]] * K(rr) / rr ** P
    ux, uy = dx / r, dy / r
    a[0] = [f * ux / M[sp[0]], f * uy / M[sp[0]]]
    a[1] = [-f * ux / M[sp[1]], -f * uy / M[sp[1]]]
    return a

def step(pos, vel, sp, h):
    sh = lambda p, v, s: [[p[i][k] + s * v[i][k] for k in range(2)] for i in range(2)]
    k1v = accel(pos, sp); k1p = vel
    k2v = accel(sh(pos, k1p, h / 2), sp); k2p = sh(vel, k1v, h / 2)
    k3v = accel(sh(pos, k2p, h / 2), sp); k3p = sh(vel, k2v, h / 2)
    k4v = accel(sh(pos, k3p, h), sp); k4p = sh(vel, k3v, h)
    np_, nv = [], []
    for i in range(2):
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

def main(rid):
    d, r, lab, n = rid.split("/")
    req = json.load(open(os.path.join(ROOT, f"requests/{d}/{r}/{lab}/{n}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/{d}/{r}/{lab}/{n}.json")))
    meas = {round(s["t"], 9): [p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]}
    law = run(req)
    wins = [5, 10, 15, 20, 25, 30]
    line = []
    for w in wins:
        s = c = 0.0
        for t, mm in meas.items():
            if t > w or t not in law: continue
            for a, b in zip(law[t], mm):
                s += (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2; c += 2
        line.append(f"t<={w}:{math.sqrt(s / c) / L:.4f}")
    print(rid, " ".join(line))
    # separation trace
    first5 = None
    rows = []
    for t in sorted(meas):
        mm = meas[t]
        ms = math.dist(mm[0], mm[1]); ls = math.dist(law[t][0], law[t][1])
        if first5 is None and ms < 5: first5 = t
        if abs(t - round(t)) < 1e-9 and int(round(t)) % 3 == 0:
            rows.append(f"  t={t:5.1f} meas_sep={ms:6.3f} law_sep={ls:6.3f} meas_pos0={mm[0]} law_pos0={[round(x,3) for x in law[t][0]]}")
    print("  first t with measured sep < 5:", first5)
    print("\n".join(rows))

if __name__ == "__main__":
    for rid in sys.argv[1:]:
        main(rid)
