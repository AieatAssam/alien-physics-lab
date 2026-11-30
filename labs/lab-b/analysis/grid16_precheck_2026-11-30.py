"""Pre-check of the 16-B grid grant (lab-b, Icarus), 2026-11-30.

Pair law: B-B acceleration magnitude rho * K(r) / r^2.5, K from the P-0037 node table, flat outside [2.5, 9].
Pure pairwise sum over all 120 pairs, equal masses. Specular walls at 0 and 10.
Usage: python3 -I grid16_precheck_2026-11-30.py
"""
import math

L = 10.0
RHO = 0.3505
NODE_R = [2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0]
NODE_K = [16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624]


def K(r, flat_beyond=True):
    if r <= NODE_R[0]:
        return NODE_K[0]
    if r >= NODE_R[-1]:
        return NODE_K[-1]
    for k in range(len(NODE_R) - 1):
        if NODE_R[k] <= r <= NODE_R[k + 1]:
            w = (r - NODE_R[k]) / (NODE_R[k + 1] - NODE_R[k])
            return NODE_K[k] + w * (NODE_K[k + 1] - NODE_K[k])


def accel(pos, rho=RHO, kscale=1.0):
    n = len(pos)
    acc = [[0.0, 0.0] for _ in range(n)]
    mind = 1e9
    for i in range(n):
        for j in range(i + 1, n):
            dx = pos[j][0] - pos[i][0]
            dy = pos[j][1] - pos[i][1]
            r = math.hypot(dx, dy)
            mind = min(mind, r)
            g = rho * kscale * K(r) / r ** 3.5
            acc[i][0] += g * dx
            acc[i][1] += g * dy
            acc[j][0] -= g * dx
            acc[j][1] -= g * dy
    return acc, mind


def run(pos0, T, dt_s=0.01, h=0.001, rho=RHO, kscale=1.0):
    pos = [list(p) for p in pos0]
    vel = [[0.0, 0.0] for _ in pos]
    n_steps = int(round(T / h))
    per = int(round(dt_s / h))
    out = [[list(p) for p in pos]]
    mind_all = 1e9
    for s in range(1, n_steps + 1):
        # RK4 on (pos, vel)
        a1, m1 = accel(pos, rho, kscale)
        mind_all = min(mind_all, m1)
        p2 = [[pos[i][k] + 0.5 * h * vel[i][k] for k in range(2)] for i in range(len(pos))]
        v2 = [[vel[i][k] + 0.5 * h * a1[i][k] for k in range(2)] for i in range(len(pos))]
        a2, _ = accel(p2, rho, kscale)
        p3 = [[pos[i][k] + 0.5 * h * v2[i][k] for k in range(2)] for i in range(len(pos))]
        v3 = [[vel[i][k] + 0.5 * h * a2[i][k] for k in range(2)] for i in range(len(pos))]
        a3, _ = accel(p3, rho, kscale)
        p4 = [[pos[i][k] + h * v3[i][k] for k in range(2)] for i in range(len(pos))]
        v4 = [[vel[i][k] + h * a3[i][k] for k in range(2)] for i in range(len(pos))]
        a4, _ = accel(p4, rho, kscale)
        for i in range(len(pos)):
            for k in range(2):
                pos[i][k] += h / 6 * (vel[i][k] + 2 * v2[i][k] + 2 * v3[i][k] + v4[i][k])
                vel[i][k] += h / 6 * (a1[i][k] + 2 * a2[i][k] + 2 * a3[i][k] + a4[i][k])
                # specular walls
                if pos[i][k] < 0.0:
                    pos[i][k] = -pos[i][k]
                    vel[i][k] = -vel[i][k]
                elif pos[i][k] > L:
                    pos[i][k] = 2 * L - pos[i][k]
                    vel[i][k] = -vel[i][k]
        if s % per == 0:
            out.append([list(p) for p in pos])
    return out, mind_all


def grid():
    pts = []
    for iy in range(4):
        for ix in range(4):
            pts.append([0.5 + 3.0 * ix, 0.5 + 3.0 * iy])
    return pts


def rmse_over_L(a, b):
    tot = 0.0
    cnt = 0
    for sa, sb in zip(a, b):
        for pa, pb in zip(sa, sb):
            for k in range(2):
                tot += (pa[k] - pb[k]) ** 2
                cnt += 1
    return math.sqrt(tot / cnt) / L


if __name__ == "__main__":
    g = grid()
    # nearest and farthest pair distances
    ds = sorted(math.dist(g[i], g[j]) for i in range(16) for j in range(i + 1, 16))
    print("pair distances: min %.3f max %.3f  count<=3.0: %d  count>9: %d" % (
        ds[0], ds[-1], sum(1 for d in ds if d <= 3.0001), sum(1 for d in ds if d > 9.0)))
    base, mind = run(g, 1.0)
    print("baseline T=1: min separation over run %.3f" % mind)
    # displacement of the model from the initial grid at t=1
    disp = [math.dist(g[i], base[-1][i]) for i in range(16)]
    print("model displacement at t=1: max %.3f mean %.3f" % (max(disp), sum(disp) / 16))
    for T in (1.0, 2.0, 3.0):
        b, _ = run(g, T, dt_s=0.01 if T <= 3 else 0.02)
        for label, kw in [("rho x0.9", dict(rho=RHO * 0.9)), ("rho x1.1", dict(rho=RHO * 1.1)),
                          ("rho x0.8", dict(rho=RHO * 0.8)), ("rho x1.2", dict(rho=RHO * 1.2)),
                          ("K x1.05 (overall)", dict(kscale=1.05)),
                          ("rho x1.02 (sub-0.02)", dict(rho=RHO * 1.02))]:
            alt, _ = run(g, T, dt_s=0.01 if T <= 3 else 0.02, **kw)
            print("T=%.1f  %-22s RMSE/L vs baseline = %.5f" % (T, label, rmse_over_L(b, alt)))
