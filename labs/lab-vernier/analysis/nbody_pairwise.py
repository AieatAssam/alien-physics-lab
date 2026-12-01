"""Pairwise-superposition N-body predictor for at-rest species-B (and A) clusters. Stdlib only.

Law (per the published pair papers P-0037 for A-A and P-0038 for B-B):
  acceleration on i from j = s * K(r) / r**2.5 * (x_j - x_i) / r,
  K = piecewise-linear node table (flat outside [2.5, 9]) shared with P-0037 and P-0038,
  s = 1 for A-A, s = RHO = 0.3505 for B-B.
Sums over all pairs. RK4, step H = 0.001. Equal masses, no walls (chambers are large enough at the designs used).

Contact is reported, not clamped: min pair separation over the run and the first time it falls to 2.0.
Usage: python3 -I nbody_pairwise.py    (prints the design scan used for pre-registration)
"""
import math

RHO = 0.3505
H = 0.001
CONTACT = 2.0
NODE_R = [2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0]
NODE_K = [16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624]


def K(r):
    if r <= NODE_R[0]:
        return NODE_K[0]
    if r >= NODE_R[-1]:
        return NODE_K[-1]
    for k in range(len(NODE_R) - 1):
        if NODE_R[k] <= r <= NODE_R[k + 1]:
            w = (r - NODE_R[k]) / (NODE_R[k + 1] - NODE_R[k])
            return NODE_K[k] + w * (NODE_K[k + 1] - NODE_K[k])
    raise ValueError("unreachable")


def accel(pos, scale):
    n = len(pos)
    acc = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = pos[j][0] - pos[i][0]
            dy = pos[j][1] - pos[i][1]
            r = math.hypot(dx, dy)
            g = scale[i][j] * K(r) / r ** 3.5
            acc[i][0] += g * dx
            acc[i][1] += g * dy
            acc[j][0] -= g * dx
            acc[j][1] -= g * dy
    return acc


def run(species, pos0, T, sample_dt):
    """species: list of 'A'/'B'. Returns (t_list, pos_list, min_sep_list, contact_time)."""
    n = len(species)
    s_of = {"A": 1.0, "B": RHO}
    scale = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j and species[i] == species[j]:
                scale[i][j] = s_of[species[i]]
    pos = [list(map(float, p)) for p in pos0]
    vel = [[0.0, 0.0] for _ in range(n)]
    # Sub-steps per sample interval: h = sample_dt / n_sub with h <= H, so the clock is exact for any sample_dt.
    n_sub = max(1, int(math.ceil(sample_dt / H - 1e-9)))
    h = sample_dt / n_sub
    steps_per = n_sub
    n_samp = int(round(T / sample_dt))
    ts, ps, mins = [0.0], [[list(p) for p in pos]], [min_sep(pos)]
    contact_time = None
    t = 0.0
    for s in range(1, n_samp + 1):
        for _ in range(steps_per):
            pos, vel = rk4(pos, vel, scale, h)
            if contact_time is None and min_sep(pos) <= CONTACT:
                contact_time = round(t + h, 6)
            t += h
        ts.append(round(s * sample_dt, 9))
        ps.append([list(p) for p in pos])
        mins.append(min_sep(pos))
    return ts, ps, mins, contact_time


def min_sep(pos):
    return min(math.dist(pos[i], pos[j]) for i in range(len(pos)) for j in range(i + 1, len(pos)))


def rk4(p, v, scale, h):
    def add(a, b, s):
        return [[a[i][k] + s * b[i][k] for k in range(2)] for i in range(len(a))]

    a1 = accel(p, scale)
    p2 = add(p, v, h / 2)
    v2 = add(v, a1, h / 2)
    a2 = accel(p2, scale)
    p3 = add(p, v2, h / 2)
    v3 = add(v, a2, h / 2)
    a3 = accel(p3, scale)
    p4 = add(p, v3, h)
    v4 = add(v, a3, h)
    a4 = accel(p4, scale)
    newp = [[p[i][k] + h / 6 * (v[i][k] + 2 * v2[i][k] + 2 * v3[i][k] + v4[i][k]) for k in range(2)]
            for i in range(len(p))]
    newv = [[v[i][k] + h / 6 * (a1[i][k] + 2 * a2[i][k] + 2 * a3[i][k] + a4[i][k]) for k in range(2)]
            for i in range(len(p))]
    return newp, newv


if __name__ == "__main__":
    designs = {
        "B4_square5_T2": (["B"] * 4, [[2.5, 2.5], [7.5, 2.5], [7.5, 7.5], [2.5, 7.5]], 2.0),
        "B3_tri4_T2": (["B"] * 3, [[3.0, 3.0], [7.0, 3.0], [5.0, 3.0 + 4 * math.sqrt(3) / 2]], 2.0),
        "A16_grid2.8_T2": (["A"] * 16, [[1.1 + 2.8 * c, 1.1 + 2.8 * r] for r in range(4) for c in range(4)], 2.0),
        "A16_grid2.8_T1": (["A"] * 16, [[1.1 + 2.8 * c, 1.1 + 2.8 * r] for r in range(4) for c in range(4)], 1.0),
    }
    for name, (sp, pos0, T) in designs.items():
        ts, ps, mins, ct = run(sp, pos0, T, 0.01)
        print(f"{name}: min_sep0={mins[0]:.3f} min_sep_end={mins[-1]:.3f} "
              f"min_over_run={min(mins):.3f} contact_time={ct}")
