"""Plumbline pair-law simulator for scoring and pre-registered predictions.

Law: acc_i = sum_j f_ij u_ij / m_i, f_ij = s_ij * q_i q_j K(r) / r^2.5, u_ij = (x_j - x_i)/r.
K: nodes 5..9 (17.834..11.624), flat below 5, tail 11.624 (9/r)^1.5 above 9.
s_ij: c_att below r=5 for attractive pairs (q_i q_j > 0), c_rep below r=5 for repulsive pairs; 1 above 5.
mode 'pb' multiplies all pairs by min(1, 0.39 + 0.30 r) (P-0053 scale).
Elastic walls at 0 and 10. RK4, step 1e-3.
"""
import json, math, sys

L = 10.0
RT = [5.0, 6.0, 7.0, 8.0, 9.0]
KT = [17.834, 16.617, 15.121, 13.432, 11.624]
Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.0, "B": 0.72, "C": 0.42}
FLOOR = 0.5  # force cap (magnitude uses max(r, 0.5)), as in P-0053 model


def K(r):
    if r <= RT[0]:
        return KT[0]
    if r >= RT[-1]:
        return KT[-1] * (9.0 / r) ** 1.5 if r > 9.0 else KT[-1]
    for i in range(4):
        if RT[i] <= r <= RT[i + 1]:
            f = (r - RT[i]) / (RT[i + 1] - RT[i])
            return KT[i] + f * (KT[i + 1] - KT[i])
    return KT[-1]


def accel(pos, qs, ms, p):
    n = len(pos)
    acc = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx, dy = pos[j][0] - pos[i][0], pos[j][1] - pos[i][1]
            r = math.hypot(dx, dy)
            if r < 1e-9:
                continue
            qq = qs[i] * qs[j]
            s = 1.0
            if p["mode"] == "pb":
                s = min(1.0, 0.39 + 0.30 * r)
            elif r < 5.0:
                s = p["c_att"] if qq > 0 else p["c_rep"]
            rf = max(r, FLOOR)
            f = s * qq * K(rf) / rf ** 2.5
            ux, uy = dx / r, dy / r
            acc[i][0] += f * ux / ms[i]
            acc[i][1] += f * uy / ms[i]
            acc[j][0] -= f * ux / ms[j]
            acc[j][1] -= f * uy / ms[j]
    return acc


def step(pos, vel, h, qs, ms, p):
    n = len(pos)
    def add(a, b, s):
        return [[a[i][k] + s * b[i][k] for k in range(2)] for i in range(n)]
    a1 = accel(pos, qs, ms, p)
    x2, v2 = add(pos, vel, h / 2), add(vel, a1, h / 2)
    a2 = accel(x2, qs, ms, p)
    x3, v3 = add(pos, v2, h / 2), add(vel, a2, h / 2)
    a3 = accel(x3, qs, ms, p)
    x4, v4 = add(pos, v3, h), add(vel, a3, h)
    a4 = accel(x4, qs, ms, p)
    pos = [[pos[i][k] + h / 6 * (vel[i][k] + 2 * v2[i][k] + 2 * v3[i][k] + v4[i][k]) for k in range(2)] for i in range(n)]
    vel = [[vel[i][k] + h / 6 * (a1[i][k] + 2 * a2[i][k] + 2 * a3[i][k] + a4[i][k]) for k in range(2)] for i in range(n)]
    for i in range(n):
        for k in range(2):
            if pos[i][k] < 0:
                pos[i][k] = -pos[i][k]; vel[i][k] = -vel[i][k]
            elif pos[i][k] > L:
                pos[i][k] = 2 * L - pos[i][k]; vel[i][k] = -vel[i][k]
    return pos, vel


def predict(setup, p, H=0.001):
    parts = setup["particles"]
    sp = [q["species"] for q in parts]
    qs = [Q[s] for s in sp]
    ms = [M[s] for s in sp]
    pos = [[float(q["pos"][0]), float(q["pos"][1])] for q in parts]
    vel = [[float(q["vel"][0]), float(q["vel"][1])] for q in parts]
    out = {}
    t = 0.0
    for tt in sorted(set(round(s["t"], 9) for s in setup["_samples"])):
        while t < tt - 1e-12:
            h = min(H, tt - t)
            pos, vel = step(pos, vel, h, qs, ms, p)
            t += h
        t = tt
        out[tt] = [list(x) for x in pos]
    return out


def score(req_path, res_path, p):
    req = json.load(open(req_path))
    res = json.load(open(res_path))
    setup = dict(req["setup"])
    setup["_samples"] = res["samples"]
    pred = predict(setup, p)
    se, n = 0.0, 0
    for s in res["samples"]:
        t = round(s["t"], 9)
        if t not in pred:
            continue
        for q in s["particles"]:
            pp = pred[t][q["id"]]
            for k in range(2):
                se += (pp[k] - q["pos"][k]) ** 2
                n += 1
    return math.sqrt(se / n) / L if n else float("nan")


if __name__ == "__main__":
    # usage: sim2.py mode c_att c_rep  req1 res1 [req2 res2 ...]
    mode, ca, cr = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
    p = {"mode": mode, "c_att": ca, "c_rep": cr}
    args = sys.argv[4:]
    vals = []
    for i in range(0, len(args), 2):
        vals.append(score(args[i], args[i + 1], p))
    print(" ".join(f"{v:.4f}" for v in vals))
