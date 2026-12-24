"""Keystone grant proposal (2026-12-24): N=8 mixed moving ring, pre-registered P-0052 extrapolation.

Integrates the P-0052 pair-sum law with N_MAX lifted to 8 (probe only) for one setup and prints
the pre-registered summary. Run with: python3 -B -I this_file.py
"""
import importlib.util, math, json, os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p52", os.path.join(ROOT, "papers/P-0052/model.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.N_MAX = 8

def ring(n, R, cx, cy, s):
    th = [math.pi / 2 + 2 * math.pi * k / n for k in range(n)]
    pos = [[round(cx + R * math.cos(t), 4), round(cy + R * math.sin(t), 4)] for t in th]
    vel = [[round(-s * math.sin(t), 4), round(s * math.cos(t), 4)] for t in th]
    return pos, vel

def minsep(p):
    return min(math.dist(p[a], p[b]) for a in range(len(p)) for b in range(a + 1, len(p)))

N, R, S, T, DT = 8, 4.5, 0.1, 30.0, 0.02
sp = list("ABCABCAB")
pos, vel = ring(N, R, 5.0, 5.0, S)
H = 0.002
p = [list(x) for x in pos]; v = [list(x) for x in vel]
t = 0.0; rows = []
for i in range(1, int(round(T / DT)) + 1):
    target = round(i * DT, 9)
    while t < target - 1e-12:
        h = min(H, target - t)
        p, v = m._step(p, v, sp, h); t += h
    t = target
    rows.append((round(t, 4), minsep(p), [list(x) for x in p]))
first = next((t for t, d, _ in rows if d < 2.5), None)
first1 = next((t for t, d, _ in rows if d < 1.0), None)
mn = min(rows, key=lambda r: r[1])
at = {tt: d for tt, d, _ in rows}
print("initial min sep", round(minsep(pos), 4))
print("first sub-2.5 t", first, " first sub-1.0 t", first1)
print("min sep at t=1.0", round(at[1.0], 4), " at t=2.0", round(at[2.0], 4), " at t=5.0", round(at[5.0], 4))
print("global min", round(mn[1], 4), "at t", mn[0])
json.dump({"pos": pos, "vel": vel, "species": sp, "T": T, "dt": DT,
           "first_sub2.5": first, "first_sub1": first1,
           "traj_sub": [(t, p_) for t, _, p_ in rows[::25]]},
          open(os.path.join(ROOT, "out/labs/lab-keystone/analysis/grant_2026-12-24_pred.json"), "w"))
