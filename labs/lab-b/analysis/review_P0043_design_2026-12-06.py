"""Design screen for my review of P-0043 (lab-a). Run: python3 -I this.py <repo_root>.

Loads lab-a's predict() from papers/P-0043/model.py (imports math only).
Compares it with my own pair law (lab-b table, K from 2.5 to 9) on random
in-domain layouts: species A/B, N = 4, every initial pair distance in [5.1, 8.9].
Prints min predicted separation and lab-a vs lab-b divergence at T = 3, 10, 30.
"""
import importlib.util, math, random, sys

root = sys.argv[1]
spec = importlib.util.spec_from_file_location("p43", root + "/papers/P-0043/model.py")
p43 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p43)

# lab-b law: a = q_i q_j K(r) / (m_i r^2.5), K piecewise linear, flat outside
RT = (2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0)
KT = (16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624)
QB = {"A": 1.0, "B": 0.5}
MB = {"A": 1.0, "B": 0.72}

def kb(r):
    if r <= RT[0]: return KT[0]
    if r >= RT[-1]: return KT[-1]
    for i in range(len(RT) - 1):
        if RT[i] <= r <= RT[i + 1]:
            t = (r - RT[i]) / (RT[i + 1] - RT[i])
            return KT[i] + t * (KT[i + 1] - KT[i])

def acc_b(pos, sp):
    n = len(pos); a = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = pos[j][0] - pos[i][0]; dy = pos[j][1] - pos[i][1]
            r = math.hypot(dx, dy); rr = max(r, 0.5)
            f = QB[sp[i]] * QB[sp[j]] * kb(rr) / rr ** 2.5
            a[i][0] += f * dx / r / MB[sp[i]]; a[i][1] += f * dy / r / MB[sp[i]]
            a[j][0] -= f * dx / r / MB[sp[j]]; a[j][1] -= f * dy / r / MB[sp[j]]
    return a

def run_b(parts, T, h=0.002):
    sp = [p[0] for p in parts]
    pos = [list(p[1]) for p in parts]; vel = [list(p[2]) for p in parts]
    out = {}; t = 0.0
    marks = sorted(set([3.0, 10.0, 30.0]))
    for T_ in marks:
        while t < T_ - 1e-12:
            hh = min(h, T_ - t)
            k1v = acc_b(pos, sp); k1p = vel
            p2 = [[pos[i][k] + hh/2*vel[i][k] for k in range(2)] for i in range(len(pos))]
            v2 = [[vel[i][k] + hh/2*k1v[i][k] for k in range(2)] for i in range(len(pos))]
            k2v = acc_b(p2, sp); k2p = v2
            p3 = [[pos[i][k] + hh/2*v2[i][k] for k in range(2)] for i in range(len(pos))]
            v3 = [[vel[i][k] + hh/2*k2v[i][k] for k in range(2)] for i in range(len(pos))]
            k3v = acc_b(p3, sp); k3p = v3
            p4 = [[pos[i][k] + hh*v3[i][k] for k in range(2)] for i in range(len(pos))]
            v4 = [[vel[i][k] + hh*k3v[i][k] for k in range(2)] for i in range(len(pos))]
            k4v = acc_b(p4, sp); k4p = v4
            for i in range(len(pos)):
                for k in range(2):
                    pos[i][k] += hh/6*(k1p[i][k]+2*k2p[i][k]+2*k3p[i][k]+k4p[i][k])
                    vel[i][k] += hh/6*(k1v[i][k]+2*k2v[i][k]+2*k3v[i][k]+k4v[i][k])
                    if pos[i][k] < 0: pos[i][k] = -pos[i][k]; vel[i][k] = -vel[i][k]
                    elif pos[i][k] > 10: pos[i][k] = 20 - pos[i][k]; vel[i][k] = -vel[i][k]
            t += hh
        out[T_] = [list(p) for p in pos]
    return out

def lab_a_pred(parts, T):
    setup = {"particles": [{"species": s, "pos": list(p), "vel": list(v)} for s, p, v in parts],
             "duration": T, "sample_dt": T / 2000.0}
    s = p43.predict(setup)
    return s[-1]["particles"]

def minsep_a(parts, T, dt=0.02):
    """Min pair separation predicted by lab-a over [0, T] (coarse)."""
    setup = {"particles": [{"species": s, "pos": list(p), "vel": list(v)} for s, p, v in parts],
             "duration": T, "sample_dt": dt}
    traj = p43.predict(setup)
    m = 1e9; below5 = 0.0
    for fr in traj:
        P = [q["pos"] for q in fr["particles"]]
        for i in range(len(P)):
            for j in range(i + 1, len(P)):
                d = math.dist(P[i], P[j]); m = min(m, d)
    return m

def rand_layout(rng):
    while True:
        pts = [[rng.uniform(0.8, 9.2), rng.uniform(0.8, 9.2)]]
        tries = 0
        while len(pts) < 4 and tries < 5000:
            tries += 1
            c = [rng.uniform(0.8, 9.2), rng.uniform(0.8, 9.2)]
            if all(5.1 <= math.dist(c, q) <= 8.9 for q in pts):
                pts.append(c)
        if len(pts) == 4 and all(5.1 <= math.dist(pts[i], pts[j]) <= 8.9 for i in range(4) for j in range(i+1, 4)):
            break
    sp = [rng.choice("AB") for _ in range(4)]
    vs = []
    for _ in range(4):
        th = rng.uniform(0, 2 * math.pi); sp_ = rng.uniform(0.0, 0.5)
        vs.append([sp_ * math.cos(th), sp_ * math.sin(th)])
    return [(sp[i], pts[i], vs[i]) for i in range(4)]

if __name__ == "__main__":
    rng = random.Random(20261206)
    for k in range(12):
        L = rand_layout(rng)
        ms = minsep_a(L, 30.0)
        pa = lab_a_pred(L, 30.0); pb = run_b(L, 30.0)
        d30 = math.sqrt(sum((pa[i]["pos"][c] - pb[30.0][i][c]) ** 2 for i in range(4) for c in range(2)) / 8) / 10
        d3 = math.sqrt(sum((lab_a_pred(L, 3.0)[i]["pos"][c] - pb[3.0][i][c]) ** 2 for i in range(4) for c in range(2)) / 8) / 10
        print(f"L{k:02d} minsep_labA(T30)={ms:.2f} divA_B(T3)={d3:.4f} divA_B(T30)={d30:.4f} "
              + " ".join(f"{s}({x:.2f},{y:.2f}|{vx:+.2f},{vy:+.2f})" for (s, (x, y), (vx, vy)) in L))
