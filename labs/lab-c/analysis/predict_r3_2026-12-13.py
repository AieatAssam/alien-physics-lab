"""Pre-registered P-0036 predictions for lab-c round 3 (2026-12-13) requests 001-006.
Pair law: acc_i = q_i q_j K(r) / (r^2.5 m_i) along the line of centres, K table of P-0036,
held constant below r 5, specular walls at 0 and 10, RK4 step 0.002. No velocity term.
Run with: python3 -I predict_r3_2026-12-13.py
"""
import math

L = 10.0
RT = (5.0, 6.0, 7.0, 8.0, 9.0)
KT = (17.834, 16.617, 15.121, 13.432, 11.624)
Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.0, "B": 0.72, "C": 0.42}


def K(r):
    if r <= RT[0]:
        return KT[0]
    if r >= RT[-1]:
        return KT[-1]
    for i in range(4):
        if RT[i] <= r <= RT[i + 1]:
            t = (r - RT[i]) / (RT[i + 1] - RT[i])
            return KT[i] + t * (KT[i + 1] - KT[i])


def acc(pos, sp):
    dx, dy = pos[1][0] - pos[0][0], pos[1][1] - pos[0][1]
    r = max(math.hypot(dx, dy), 0.5)
    f = Q[sp[0]] * Q[sp[1]] * K(r) / r ** 2.5
    ux, uy = dx / math.hypot(dx, dy), dy / math.hypot(dx, dy)
    return [[f * ux / M[sp[0]], f * uy / M[sp[0]]], [-f * ux / M[sp[1]], -f * uy / M[sp[1]]]]


def run(parts, T, dt_s, h=0.002):
    sp = [s for s, _ in parts]
    pos = [list(p) for _, p in parts]
    vel = [[0.0, 0.0], [0.0, 0.0]]
    t, out = 0.0, []
    n = int(round(T / dt_s))
    for i in range(1, n + 1):
        target = i * dt_s
        while t < target - 1e-12:
            hh = min(h, target - t)
            a1 = acc(pos, sp)
            p2 = [[pos[k][d] + hh / 2 * vel[k][d] for d in range(2)] for k in range(2)]
            v2 = [[vel[k][d] + hh / 2 * a1[k][d] for d in range(2)] for k in range(2)]
            a2 = acc(p2, sp)
            p3 = [[pos[k][d] + hh / 2 * v2[k][d] for d in range(2)] for k in range(2)]
            v3 = [[vel[k][d] + hh / 2 * a2[k][d] for d in range(2)] for k in range(2)]
            a3 = acc(p3, sp)
            p4 = [[pos[k][d] + hh * v3[k][d] for d in range(2)] for k in range(2)]
            v4 = [[vel[k][d] + hh * a3[k][d] for d in range(2)] for k in range(2)]
            a4 = acc(p4, sp)
            for k in range(2):
                for d in range(2):
                    pos[k][d] += hh / 6 * (vel[k][d] + 2 * v2[k][d] + 2 * v3[k][d] + v4[k][d])
                    vel[k][d] += hh / 6 * (a1[k][d] + 2 * a2[k][d] + 2 * a3[k][d] + a4[k][d])
                    if pos[k][d] < 0:
                        pos[k][d], vel[k][d] = -pos[k][d], -vel[k][d]
                    elif pos[k][d] > L:
                        pos[k][d], vel[k][d] = 2 * L - pos[k][d], -vel[k][d]
            t += hh
        out.append((target, math.dist(pos[0], pos[1]), [p[:] for p in pos]))
    return out


CASES = {
    "001 A-B rest r0 4.0 T10": ([("A", (3, 5)), ("B", (7, 5))], 10.0, 0.005),
    "002 C-C rest r0 4.0 T10": ([("C", (3, 5)), ("C", (7, 5))], 10.0, 0.005),
    "003 B-B rest r0 4.0 T10": ([("B", (3, 5)), ("B", (7, 5))], 10.0, 0.005),
    "004 A-C rest r0 4.5 T30": ([("A", (2.5, 5)), ("C", (7.0, 5))], 30.0, 0.02),
    "005 A-C rest r0 2.0 T10": ([("A", (4, 5)), ("C", (6, 5))], 10.0, 0.005),
    "006 B-C rest r0 1.0 T10": ([("B", (4.5, 5)), ("C", (5.5, 5))], 10.0, 0.005),
}

if __name__ == "__main__":
    for name, (parts, T, dts) in CASES.items():
        tr = run(parts, T, dts)
        seps = [(t, s) for t, s, _ in tr]
        mx = max(seps, key=lambda x: x[1])
        mn = min(seps, key=lambda x: x[1])
        after = [s for t, s in seps if t > 0.5]
        first_below_1 = next((t for t, s in seps if s < 1.0), None)
        print(f"{name}: r0 {seps[0][1] if False else math.dist(*[p for _, p in parts])}"
              f" max sep {mx[1]:.3f} at t {mx[0]:.3f};"
              f" min sep {mn[1]:.3f} at t {mn[0]:.3f};"
              f" sep<1 first at t {first_below_1};"
              f" max after t0.5 {max(after):.3f}")
