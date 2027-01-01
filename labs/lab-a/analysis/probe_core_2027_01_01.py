"""Radial acceleration of 2-body probes (2027-01-01 r1 lab-a 004-024).
Fits r(t) over all samples with a polynomial of degree 4 (least squares, pure python),
reports initial radial acceleration a0 = 2*c2 and the radial velocity v0 = c1, and compares
with the P-0057/P-0059 pair law (unit mass ratio handled via M, Q, K table as in P-0059)."""
import json, math, os, sys
BASE = "/home/runner/work/alien-physics-lab/alien-physics-lab"
Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.0, "B": 0.72, "C": 0.42}
NODE_R = [2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0]
NODE_K = [16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624]
def K(r):
    if r <= NODE_R[0]: return NODE_K[0]
    for i in range(len(NODE_R) - 1):
        if NODE_R[i] <= r <= NODE_R[i + 1]:
            w = (r - NODE_R[i]) / (NODE_R[i + 1] - NODE_R[i]); return NODE_K[i] + w * (NODE_K[i + 1] - NODE_K[i])
    return NODE_K[-1]
def h1_acc(r, si, sj):
    # radial acceleration on particle i toward j (positive = attraction toward j is negative sign)
    rr = max(r, 0.5); f = Q[si] * Q[sj] * K(rr) / rr ** 2.5   # + means repulsion in this convention
    return f / M[si], f / M[sj]

def polyfit(ts, ys, deg):
    n = deg + 1
    A = [[sum(t ** (i + j) for t in ts) for j in range(n)] for i in range(n)]
    b = [sum(y * t ** i for t, y in zip(ts, ys)) for i in range(n)]
    # gaussian elimination
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(A[r][i])); A[i], A[p] = A[p], A[i]; b[i], b[p] = b[p], b[i]
        for r in range(i + 1, n):
            f = A[r][i] / A[i][i]
            for c in range(i, n): A[r][c] -= f * A[i][c]
            b[r] -= f * b[i]
    x = [0.0] * n
    for i in reversed(range(n)):
        x[i] = (b[i] - sum(A[i][c] * x[c] for c in range(i + 1, n))) / A[i][i]
    return x

if __name__ == "__main__":
    # geometry check: requested vs measured t=0 separation
    print("run  sp  req_sep  meas_r0  v0_rad  a0_fit(rel)  law_a0(H1 rel, repulsive +)")
    for k in range(4, 25):
        key = f"{k:03d}"
        rq = json.load(open(f"{BASE}/requests/2027-01-01/r1/lab-a/{key}.json"))
        rs = json.load(open(f"{BASE}/results/2027-01-01/r1/lab-a/{key}.json"))
        P = rq["setup"]["particles"]
        req = math.dist(P[0]["pos"], P[1]["pos"])
        si, sj = P[0]["species"], P[1]["species"]
        S = rs["samples"]
        ts = [s["t"] for s in S]
        rad = []
        for s in S:
            a, b = s["particles"][0]["pos"], s["particles"][1]["pos"]
            rad.append(math.dist(a, b))
        c = polyfit(ts, rad, 4)
        r0 = c[0]; v0 = c[1]; a0 = 2 * c[2]
        # law relative accel (separation direction): a_rel = a_i - a_j, with mass factors; H1 force sign:
        # f>0 pushes apart (Q_i Q_j>0 repels). relative radial accel = f/M_i + f/M_j
        fi, fj = h1_acc(req, si, sj)
        law = fi + fj
        if si == sj and si in Q: pass
        print(f"{key} {si}{sj} {req:.3f} {r0:.4f} {v0:+.3f} {a0:+.2f}  {law:+.2f}  (QiQj={Q[si]*Q[sj]:+.2f})")
