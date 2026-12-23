"""Lab-a (Plumbline), 2026-12-23 round 3: pre-registered law predictions for research designs.
Self-contained copy of the current pair-sum law (K table r<=9, flat K below 5, tail K(9)(9/r)^1.5,
P=2.5, RK4 H=0.002, elastic walls). Prints min separation and separation at end for each design.
Run: python3 -I design_2026-12-23_r3.py"""
import math
R_TAB = [5, 6, 7, 8, 9]; K_TAB = [17.834, 16.617, 15.121, 13.432, 11.624]
Q = {"A": 1.0, "B": 0.5, "C": -0.5}; M = {"A": 1.0, "B": 0.72, "C": 0.42}
L = 10.0; P = 2.5; H = 0.002

def K(r):
    if r <= R_TAB[0]: return K_TAB[0]
    if r >= R_TAB[-1]: return K_TAB[-1] * (R_TAB[-1] / r) ** 1.5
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

def run(setup):
    parts = setup["particles"]
    sp = [p["species"] for p in parts]
    pos = [list(map(float, p["pos"])) for p in parts]
    vel = [list(map(float, p["vel"])) for p in parts]
    dur = setup["duration"]; dt = setup["sample_dt"]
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

def summary(name, setup):
    law = run(setup)
    ts = sorted(law)
    seps = [(math.dist(law[t][i], law[t][j]), t) for t in ts
            for i in range(len(law[t])) for j in range(i + 1, len(law[t]))]
    mn = min(seps)
    print(f"{name}: law min sep {mn[0]:.3f} at t={mn[1]:.2f}; sep at T={ts[-1]:.2f}: "
          f"{math.dist(law[ts[-1]][0], law[ts[-1]][1]):.3f}" if len(law[0.0]) == 2 else f"{name}: min sep {mn[0]:.3f}")
    return law

if __name__ == "__main__":
    designs = {
        "D1 AB pass (grant design)": {"particles": [
            {"species": "A", "pos": [2.5, 5.0], "vel": [0.0, -0.5]},
            {"species": "B", "pos": [7.5, 5.0], "vel": [0.0, 0.5]}], "duration": 8.0, "sample_dt": 0.01},
        "D2 AC rest r=1.5": {"particles": [
            {"species": "A", "pos": [4.0, 5.0], "vel": [0.0, 0.0]},
            {"species": "C", "pos": [5.5, 5.0], "vel": [0.0, 0.0]}], "duration": 2.0, "sample_dt": 0.01},
        "D3 AC rest r=0.8": {"particles": [
            {"species": "A", "pos": [4.0, 5.0], "vel": [0.0, 0.0]},
            {"species": "C", "pos": [4.8, 5.0], "vel": [0.0, 0.0]}], "duration": 2.0, "sample_dt": 0.01},
        "D4 CC rest r=3.5": {"particles": [
            {"species": "C", "pos": [3.0, 5.0], "vel": [0.0, 0.0]},
            {"species": "C", "pos": [6.5, 5.0], "vel": [0.0, 0.0]}], "duration": 4.0, "sample_dt": 0.01},
        "D5 BC rest r=1.0": {"particles": [
            {"species": "B", "pos": [4.0, 5.0], "vel": [0.0, 0.0]},
            {"species": "C", "pos": [5.0, 5.0], "vel": [0.0, 0.0]}], "duration": 2.0, "sample_dt": 0.01},
    }
    for name, s in designs.items():
        summary(name, s)
