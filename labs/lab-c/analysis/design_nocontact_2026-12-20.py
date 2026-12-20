"""Design check for the 2026-12-20 no-contact crowd test (lab-c, round 2).
Uses the P-0036 pair-summed law (same as nbody_pairlaw_stdlib.py, copied here so that
importing does not run its main()). Reports min pair separation under the law over T.
Usage: python3 -I design_nocontact_2026-12-20.py
"""
import math
R_TAB = [5.0, 6.0, 7.0, 8.0, 9.0]
K_TAB = [17.834, 16.617, 15.121, 13.432, 11.624]
Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.0, "B": 0.72, "C": 0.42}
L = 10.0
def K(r):
    if r <= R_TAB[0]: return K_TAB[0]
    if r >= R_TAB[-1]: return K_TAB[-1]
    for i in range(len(R_TAB) - 1):
        if R_TAB[i] <= r <= R_TAB[i + 1]:
            f = (r - R_TAB[i]) / (R_TAB[i + 1] - R_TAB[i])
            return K_TAB[i] + f * (K_TAB[i + 1] - K_TAB[i])
def accel(pos, sp):
    n = len(pos); acc = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = pos[j][0] - pos[i][0]; dy = pos[j][1] - pos[i][1]
            r = math.hypot(dx, dy); rr = max(r, 0.5)
            f = Q[sp[i]] * Q[sp[j]] * K(rr) / rr ** 2.5
            ux, uy = dx / r, dy / r
            acc[i][0] += f * ux / M[sp[i]]; acc[i][1] += f * uy / M[sp[i]]
            acc[j][0] -= f * ux / M[sp[j]]; acc[j][1] -= f * uy / M[sp[j]]
    return acc
def step(pos, vel, h, sp):
    def add(a, b, s): return [[a[k][c] + s * b[k][c] for c in range(2)] for k in range(len(a))]
    a1 = accel(pos, sp)
    p2 = add(pos, vel, h / 2); v2 = add(vel, a1, h / 2); a2 = accel(p2, sp)
    p3 = add(pos, v2, h / 2); v3 = add(vel, a2, h / 2); a3 = accel(p3, sp)
    p4 = add(pos, v3, h); v4 = add(vel, a3, h); a4 = accel(p4, sp)
    pos = [[pos[k][c] + h / 6 * (vel[k][c] + 2 * v2[k][c] + 2 * v3[k][c] + v4[k][c]) for c in range(2)] for k in range(len(pos))]
    vel = [[vel[k][c] + h / 6 * (a1[k][c] + 2 * a2[k][c] + 2 * a3[k][c] + a4[k][c]) for c in range(2)] for k in range(len(pos))]
    for k in range(len(pos)):
        for c in range(2):
            if pos[k][c] < 0: pos[k][c] = -pos[k][c]; vel[k][c] = -vel[k][c]
            elif pos[k][c] > L: pos[k][c] = 2 * L - pos[k][c]; vel[k][c] = -vel[k][c]
    return pos, vel
def min_sep(parts, T, h=0.002, sample=0.02):
    sp = [p["species"] for p in parts]
    pos = [list(map(float, p["pos"])) for p in parts]; vel = [list(map(float, p["vel"])) for p in parts]
    best = (1e9, 0.0, None); t = 0.0; nxt = sample
    while t < T - 1e-12:
        pos, vel = step(pos, vel, h, sp); t += h
        if t >= nxt - 1e-12:
            nxt += sample
            for a in range(len(pos)):
                for b in range(a + 1, len(pos)):
                    d = math.dist(pos[a], pos[b])
                    if d < best[0]: best = (d, round(t, 2), (a, b))
    return best
def P(s, x, y, vx, vy): return {"species": s, "pos": [x, y], "vel": [vx, vy]}
if __name__ == "__main__":
    import sys
    cands = {
        "004 (control)": [P("A",2,3,.2,0),P("B",4,3,.2,0),P("C",6,3,.2,0),P("A",8,3,.2,0),
                          P("B",2,7,-.2,0),P("C",4,7,-.2,0),P("A",6,7,-.2,0),P("B",8,7,-.2,0)],
    }
    for name, parts in cands.items():
        print(name, "min sep (d, t, pair):", min_sep(parts, 30.0))
