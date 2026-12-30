"""lab-c (Nullius) grant design, 2026-12-30: law C prediction for a head-on A-A pass.
Run as: python3 -I grant_lawC_headon_AA_2026-12-30.py
"""
import math

Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.0, "B": 0.72, "C": 0.42}
L = 10.0
KN = [(5.0, 17.834), (6.0, 16.617), (7.0, 15.121), (8.0, 13.432), (9.0, 11.624)]


def K(r):
    if r <= KN[0][0]:
        return KN[0][1]
    if r >= KN[-1][0]:
        return KN[-1][1]
    for (r0, k0), (r1, k1) in zip(KN, KN[1:]):
        if r0 <= r <= r1:
            return k0 + (r - r0) / (r1 - r0) * (k1 - k0)
    return KN[-1][1]


def s(r):
    return min(1.0, 0.39 + 0.30 * r)


def accel(pos, sp):
    n = len(pos)
    a = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = pos[j][0] - pos[i][0]
            dy = pos[j][1] - pos[i][1]
            r = math.hypot(dx, dy)
            if r < 1e-12:
                continue
            rr = max(r, 0.5)
            f = s(rr) * Q[sp[i]] * Q[sp[j]] * K(rr) / rr ** 2.5
            ux, uy = dx / r, dy / r
            a[i][0] += f * ux / M[sp[i]]
            a[i][1] += f * uy / M[sp[i]]
            a[j][0] -= f * ux / M[sp[j]]
            a[j][1] -= f * uy / M[sp[j]]
    return a


def walls(x, u):
    if x < 0.0:
        return -x, -u
    if x > L:
        return 2 * L - x, -u
    return x, u


def step(pos, vel, sp, h):
    n = len(pos)

    def sh(p, v, c):
        return [[p[i][k] + c * v[i][k] for k in range(2)] for i in range(n)]

    a1 = accel(pos, sp)
    p2, v2 = sh(pos, vel, h / 2), sh(vel, a1, h / 2)
    a2 = accel(p2, sp)
    p3, v3 = sh(pos, v2, h / 2), sh(vel, a2, h / 2)
    a3 = accel(p3, sp)
    p4, v4 = sh(pos, v3, h), sh(vel, a3, h)
    a4 = accel(p4, sp)
    np_, nv = [], []
    for i in range(n):
        pp, vv = [0.0, 0.0], [0.0, 0.0]
        for k in range(2):
            x = pos[i][k] + h / 6 * (vel[i][k] + 2 * v2[i][k] + 2 * v3[i][k] + v4[i][k])
            u = vel[i][k] + h / 6 * (a1[i][k] + 2 * a2[i][k] + 2 * a3[i][k] + a4[i][k])
            pp[k], vv[k] = walls(x, u)
        np_.append(pp)
        nv.append(vv)
    return np_, nv


def run(pos, vel, sp, T, h=0.001, times=(1, 2, 3)):
    t = 0.0
    minsep, tmin = 1e9, 0.0
    marks = {}
    steps = int(round(T / h))
    for k in range(1, steps + 1):
        pos, vel = step(pos, vel, sp, h)
        t = k * h
        sep = math.dist(pos[0], pos[1])
        if sep < minsep:
            minsep, tmin = sep, t
        for tm in times:
            if abs(t - tm) < h / 2:
                marks[tm] = sep
    return minsep, tmin, marks


if __name__ == "__main__":
    # Head-on A-A: centres 2.0 apart on the x axis, closing at relative speed 1.0.
    pos = [[4.0, 5.0], [6.0, 5.0]]
    vel = [[0.5, 0.0], [-0.5, 0.0]]
    ms, tm, marks = run(pos, vel, ["A", "A"], 3.0)
    print("headon AA lawC minsep %.3f at t %.3f; sep t1 %.2f t2 %.2f t3 %.2f" % (ms, tm, marks[1], marks[2], marks[3]))
    # Head-on A-B for comparison (A moves +x, B moves -x).
    ms, tm, marks = run(pos, vel, ["A", "B"], 3.0)
    print("headon AB lawC minsep %.3f at t %.3f; sep t1 %.2f t2 %.2f t3 %.2f" % (ms, tm, marks[1], marks[2], marks[3]))
