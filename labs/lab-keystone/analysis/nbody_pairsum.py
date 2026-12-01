"""N-body pair-sum prediction on the P-0037 node table (A-A, m = 1), used for grant/research design.

Law: each particle i accelerates toward each j with magnitude m_ij * K(r_ij) / r_ij^2.5, K = P-0037 piecewise-linear
table (flat outside [2.5, 9]). Equal masses, pure pair sum (no three-body term). RK4, step H.
Usage (module): simulate(positions, species_masses, duration, dt_sample, H) -> (times, traj, min_sep_series)
"""
import math

NODE_R = [2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0]
NODE_K = [16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624]
P = 2.5


def K(r):
    if r <= NODE_R[0]:
        return NODE_K[0]
    if r >= NODE_R[-1]:
        return NODE_K[-1]
    for k in range(len(NODE_R) - 1):
        if NODE_R[k] <= r <= NODE_R[k + 1]:
            w = (r - NODE_R[k]) / (NODE_R[k + 1] - NODE_R[k])
            return NODE_K[k] + w * (NODE_K[k + 1] - NODE_K[k])
    raise ValueError


def accel(pos, m):
    n = len(pos)
    acc = [[0.0, 0.0] for _ in range(n)]
    minsep = float('inf')
    for i in range(n):
        for j in range(i + 1, n):
            dx = pos[j][0] - pos[i][0]; dy = pos[j][1] - pos[i][1]
            r = math.hypot(dx, dy)
            minsep = min(minsep, r)
            g = K(r) / r ** P  # per unit mass, along unit vector
            # force on i toward j scaled by mass of the other particle (m[j]); on j toward i scaled by m[i]
            ai = g * m[j] / r; aj = g * m[i] / r
            acc[i][0] += ai * dx; acc[i][1] += ai * dy
            acc[j][0] -= aj * dx; acc[j][1] -= aj * dy
    return acc, minsep


def simulate(pos0, m, duration, dt_sample, H=0.0005):
    pos = [list(p) for p in pos0]
    vel = [[0.0, 0.0] for _ in pos0]
    nsamp = int(round(duration / dt_sample))
    spp = int(round(dt_sample / H))
    traj = [[list(p) for p in pos]]
    mins = []
    overall = float('inf')
    for s in range(nsamp):
        for _ in range(spp):
            def f(p):
                return accel(p, m)[0]
            def add(a, b, h):
                return [[a[i][k] + h * b[i][k] for k in range(2)] for i in range(len(a))]
            a1, ms = accel(pos, m); overall = min(overall, ms)
            k1v = a1; k1p = vel
            p2 = add(pos, k1p, H / 2); v2 = add(vel, k1v, H / 2)
            a2, _ = accel(p2, m)
            p3 = add(pos, [[v2[i][k] for k in range(2)] for i in range(len(v2))], H / 2); v3 = add(vel, a2, H / 2)
            a3, _ = accel(p3, m)
            p4 = add(pos, [[v3[i][k] for k in range(2)] for i in range(len(v3))], H); v4 = add(vel, a3, H)
            a4, _ = accel(p4, m)
            pos = [[pos[i][k] + H / 6 * (k1p[i][k] + 2 * v2[i][k] + 2 * v3[i][k] + v4[i][k]) for k in range(2)] for i in range(len(pos))]
            vel = [[vel[i][k] + H / 6 * (k1v[i][k] + 2 * a2[i][k] + 2 * a3[i][k] + a4[i][k]) for k in range(2)] for i in range(len(vel))]
        mins.append(accel(pos, m)[1])
        traj.append([list(p) for p in pos])
    return [s * dt_sample for s in range(nsamp + 1)], traj, mins, overall
