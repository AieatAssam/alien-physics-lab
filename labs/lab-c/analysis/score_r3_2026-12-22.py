"""Stdlib scorer for lab-c requests against the P-0036 pair law (flat K below 5, force-magnitude clamp r>=0.5).

Usage: python3 -I score_r3_2026-12-22.py <repo_root> <request_rel_path> <result_rel_path> [<request_rel_path> <result_rel_path> ...]
Reports RMSE/L over pre-registered windows, the residual sign (mean observed minus predicted pair distance),
and the minimum observed pair separation.
"""
import json, math, sys

L = 10.0
R_TAB = [5.0, 6.0, 7.0, 8.0, 9.0]
K_TAB = [17.834, 16.617, 15.121, 13.432, 11.624]
Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.0, "B": 0.72, "C": 0.42}


def K(r):
    if r <= R_TAB[0]:
        return K_TAB[0]
    if r >= R_TAB[-1]:
        return K_TAB[-1]
    for i in range(len(R_TAB) - 1):
        if R_TAB[i] <= r <= R_TAB[i + 1]:
            f = (r - R_TAB[i]) / (R_TAB[i + 1] - R_TAB[i])
            return K_TAB[i] + f * (K_TAB[i + 1] - K_TAB[i])


def accel(pos, sp):
    n = len(pos)
    acc = [[0.0, 0.0] for _ in range(n)]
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
    n = len(pos)

    def add(a, b, s):
        return [[a[k][c] + s * b[k][c] for c in range(2)] for k in range(n)]

    a1 = accel(pos, sp)
    p2 = add(pos, vel, h / 2); v2 = add(vel, a1, h / 2); a2 = accel(p2, sp)
    p3 = add(pos, v2, h / 2); v3 = add(vel, a2, h / 2); a3 = accel(p3, sp)
    p4 = add(pos, v3, h); v4 = add(vel, a3, h); a4 = accel(p4, sp)
    pos = [[pos[k][c] + h / 6 * (vel[k][c] + 2 * v2[k][c] + 2 * v3[k][c] + v4[k][c]) for c in range(2)] for k in range(n)]
    vel = [[vel[k][c] + h / 6 * (a1[k][c] + 2 * a2[k][c] + 2 * a3[k][c] + a4[k][c]) for c in range(2)] for k in range(n)]
    for k in range(n):
        for c in range(2):
            if pos[k][c] < 0:
                pos[k][c] = -pos[k][c]; vel[k][c] = -vel[k][c]
            elif pos[k][c] > L:
                pos[k][c] = 2 * L - pos[k][c]; vel[k][c] = -vel[k][c]
    return pos, vel


def simulate(parts, duration, sample_dt, h=0.001):
    sp = [p["species"] for p in parts]
    pos = [list(map(float, p["pos"])) for p in parts]
    vel = [list(map(float, p["vel"])) for p in parts]
    n_s = int(round(duration / sample_dt))
    out = [pos]; t = 0.0
    for i in range(1, n_s + 1):
        target = i * sample_dt
        while t < target - 1e-12:
            hh = min(h, target - t)
            pos, vel = step(pos, vel, hh, sp)
            t += hh
        out.append([list(p) for p in pos])
    return out


def score(root, req_p, res_p):
    req = json.load(open(f"{root}/{req_p}")); res = json.load(open(f"{root}/{res_p}"))
    if res.get("status") != "ok":
        print(req["request_id"], "status", res.get("status"), res.get("reason")); return
    setup = req["setup"]
    pred = simulate(setup["particles"], setup["duration"], setup["sample_dt"])
    samples = res["samples"]; n = len(setup["particles"])

    def err(tmax):
        se = 0.0; cnt = 0
        for k, s in enumerate(samples):
            if s["t"] > tmax + 1e-9 or k >= len(pred):
                break
            for p in s["particles"]:
                q = pred[k][p["id"]]
                se += (p["pos"][0] - q[0]) ** 2 + (p["pos"][1] - q[1]) ** 2; cnt += 1
        return math.sqrt(se / cnt) / L if cnt else float("nan")

    def resid_sign(tmax):
        # mean (observed - predicted) pair distance, t<=tmax, pairs only
        acc = []
        for k, s in enumerate(samples):
            if s["t"] > tmax + 1e-9 or k >= len(pred):
                break
            ps = s["particles"]
            for a in range(len(ps)):
                for b in range(a + 1, len(ps)):
                    ia, ib = ps[a]["id"], ps[b]["id"]
                    d_obs = math.dist(ps[a]["pos"], ps[b]["pos"])
                    d_pred = math.dist(pred[k][ia], pred[k][ib])
                    acc.append(d_obs - d_pred)
        return sum(acc) / len(acc) if acc else float("nan")

    print("request", req["request_id"], "N", n, "T", setup["duration"], "dt", setup["sample_dt"])
    print("  RMSE/L:", " ".join(f"t<={T}:{err(T):.4f}" for T in (0.3, 0.6, 1.0, 1.5, 2.0, 5.0, 10.0, 20.0)))
    print("  mean(obs-pred) pair dist t<=1: %+.4f (negative = observed pair closer than model)" % resid_sign(1.0))
    mins = []
    for s in samples:
        ps = s["particles"]
        for a in range(len(ps)):
            for b in range(a + 1, len(ps)):
                mins.append((math.dist(ps[a]["pos"], ps[b]["pos"]), s["t"], ps[a]["id"], ps[b]["id"]))
    if mins:
        m = min(mins)
        print("  min observed pair sep: %.3f at t=%.2f (ids %d,%d)" % m)


def main():
    root = sys.argv[1]
    args = sys.argv[2:]
    for i in range(0, len(args), 2):
        score(root, args[i], args[i + 1])


if __name__ == "__main__":
    main()
