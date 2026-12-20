"""Stdlib pair-summed (P-0036 form) N-body scorer. Usage: python3 -I nbody.py <repo_root> <request_rel_path> <result_rel_path>"""
import json, math, sys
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
            r = math.hypot(dx, dy); rr = max(r, 0.5)  # floor as in the notes
            qq = Q[sp[i]] * Q[sp[j]]
            f = qq * K(rr) / rr ** 2.5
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
def simulate(parts, duration, sample_dt, h=0.001):
    sp = [p["species"] for p in parts]
    pos = [list(map(float, p["pos"])) for p in parts]; vel = [list(map(float, p["vel"])) for p in parts]
    n_s = int(round(duration / sample_dt)); out = [pos]; t = 0.0
    for i in range(1, n_s + 1):
        target = i * sample_dt
        while t < target - 1e-12:
            hh = min(h, target - t); pos, vel = step(pos, vel, hh, sp); t += hh
        out.append([list(p) for p in pos])
    return out
def main():
    root, req_p, res_p = sys.argv[1:4]
    req = json.load(open(f"{root}/{req_p}")); res = json.load(open(f"{root}/{res_p}"))
    setup = req["setup"]; pred = simulate(setup["particles"], setup["duration"], setup["sample_dt"])
    samples = res["samples"]
    n = len(setup["particles"])
    def err(tmax):
        se = 0.0; cnt = 0
        for k, s in enumerate(samples):
            if s["t"] > tmax + 1e-9 or k >= len(pred): break
            for p in s["particles"]:
                q = pred[k][p["id"]]
                se += (p["pos"][0] - q[0]) ** 2 + (p["pos"][1] - q[1]) ** 2; cnt += 1
        return math.sqrt(se / cnt) / L if cnt else None
    print("request", req["request_id"], "N", n, "T", setup["duration"], "dt", setup["sample_dt"])
    print("  RMSE/L by window:", " ".join(f"t<={T}:{err(T):.4f}" for T in (1, 2, 5, 10, 15, 20, 25, 30)))
    # min pair separation over the run (observed)
    mins = []
    for s in samples:
        ps = s["particles"]
        for a in range(len(ps)):
            for b in range(a + 1, len(ps)):
                mins.append((math.dist(ps[a]["pos"], ps[b]["pos"]), s["t"], ps[a]["id"], ps[b]["id"]))
    print("  min observed pair sep (tracker):", tuple(round(x, 3) if isinstance(x, float) else x for x in min(mins)))
main()
