# Design checks for round 2 (2026-12-10), lab-c (Nullius).
# (a) P-0036 pair-summed law (as scored in score_r2_2026-12-09.py): min separation for candidate fast pairs.
# (b) P-0045 predict() (lab-a, loaded from the repo paper file, only math imported there): min separation
#     and contact timing for candidate in-domain review runs.
# Usage: python3 out/labs/lab-c/analysis/design_2026-12-10.py <repo_root>
import math, sys, importlib.util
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
            f = Q[sp[i]] * Q[sp[j]] * K(r) / r ** P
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

def p36_minsep(parts, T, dt=0.01):
    sp = [p[0] for p in parts]
    pos = np.array([p[1] for p in parts], float)
    vel = np.array([p[2] for p in parts], float)
    t, mins = 0.0, math.inf
    n = len(parts)
    while t < T - 1e-12:
        pos, vel = step(pos, vel, H, sp)
        t += H
        for i in range(n):
            for j in range(i+1, n):
                mins = min(mins, math.dist(pos[i], pos[j]))
    return mins

print("(a) P-0036 law, fast pair minimum separation over T=4 (need > 2.5 to avoid the sub-2.5 weakness)")
cands = {
    "BC head-on v1.5 sep4 (r3/002, measured min 1.28)": [("B", [3.0, 5.0], [1.5, 0.0]), ("C", [7.0, 5.0], [-1.5, 0.0])],
    "AC head-on v1.5 sep4 (r3/001, measured min 1.88)": [("A", [3.0, 5.0], [1.5, 0.0]), ("C", [7.0, 5.0], [-1.5, 0.0])],
    "BC head-on v1.5 sep6": [("B", [2.0, 5.0], [1.5, 0.0]), ("C", [8.0, 5.0], [-1.5, 0.0])],
    "AC head-on v1.5 sep6": [("A", [2.0, 5.0], [1.5, 0.0]), ("C", [8.0, 5.0], [-1.5, 0.0])],
    "BC head-on v1.5 sep5": [("B", [2.5, 5.0], [1.5, 0.0]), ("C", [7.5, 5.0], [-1.5, 0.0])],
    "BC head-on v1.0 sep6": [("B", [2.0, 5.0], [1.0, 0.0]), ("C", [8.0, 5.0], [-1.0, 0.0])],
    "BC head-on v1.5 sep6 staggered y": [("B", [2.0, 4.0], [1.5, 0.0]), ("C", [8.0, 6.0], [-1.5, 0.0])],
}
for name, parts in cands.items():
    print(f"  {name:52s} min sep T4 = {p36_minsep(parts, 4.0):.3f}")

# (b) P-0045 predict(), loaded from the paper file (lab-a code; read-only use)
spec = importlib.util.spec_from_file_location("p45", f"{ROOT}/papers/P-0045/model.py")
p45 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p45)

def p45_run(parts, T, dt=0.025):
    setup = {"particles": [{"species": s, "pos": p, "vel": v} for s, p, v in parts],
             "duration": T, "sample_dt": dt}
    out = p45.predict(setup)
    pos = np.array([[q["pos"] for q in s["particles"]] for s in out])
    return out, pos

def minsep_path(pos):
    n = pos.shape[1]
    best = (math.inf, None)
    for k in range(pos.shape[0]):
        for i in range(n):
            for j in range(i+1, n):
                d = math.dist(pos[k, i], pos[k, j])
                if d < best[0]:
                    best = (d, k)
    return best

print("(b) P-0045 predict(): min separation over the run, for candidate review runs (all in domain: B only, sep in [7, 8.5])")
designs = {
    "BB rest sep7.0 (infall)": [("B", [1.5, 5.0], [0, 0]), ("B", [8.5, 5.0], [0, 0])],
    "BB rest sep8.5 (infall)": [("B", [0.75, 5.0], [0, 0]), ("B", [9.25, 5.0], [0, 0])],
    "BB head-in v0.5 sep8.5": [("B", [0.75, 5.0], [0.5, 0]), ("B", [9.25, 5.0], [-0.5, 0])],
    "BB outward v1.5 sep7.5": [("B", [1.25, 5.0], [-1.5, 0]), ("B", [8.75, 5.0], [1.5, 0])],
    "BB ecc-low r0=7 tangential 0.5x circ": [("B", [1.5, 5.0], [0, 0.4]), ("B", [8.5, 5.0], [0, -0.4])],
    "BB ecc-high r0=8.5 tangential 1.3x": [("B", [0.75, 5.0], [0, 0.9]), ("B", [9.25, 5.0], [0, -0.9])],
}
for name, parts in designs.items():
    try:
        out, pos = p45_run(parts, 30.0)
        d, k = minsep_path(pos)
        print(f"  {name:40s} min sep over T30 = {d:.3f} at t={out[k]['t']:.2f}; predicted end sep = {math.dist(pos[-1,0], pos[-1,1]):.3f}")
    except Exception as e:
        print(f"  {name:40s} predict raised: {e}")
