"""lab-c (Nullius) round 2, 2026-12-29: write experiment requests.

Computes law C predictions (min separation and its time) for the grazing sweep
before filing, so the pre-registered numbers are fixed in the request text.
Run as: python3 -I make_requests_2026-12-29.py <repo_root>
Writes under <repo_root>/out/requests/2026-12-29/r2/lab-c/.
"""
import json
import math
import os
import sys

ROOT = sys.argv[1]
REQ_DIR = os.path.join(ROOT, "out", "requests", "2026-12-29", "r2", "lab-c")

# Law C (lab-c standing law): |F| = s(r) qi qj K(r) / r^2.5, positive product attracts.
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


def law_c_min_sep(parts, T, h=0.001):
    sp = [p["species"] for p in parts]
    pos = [list(map(float, p["pos"])) for p in parts]
    vel = [list(map(float, p["vel"])) for p in parts]
    best, tbest = 1e9, 0.0
    t = 0.0
    while t < T - 1e-12:
        pos, vel = step(pos, vel, sp, h)
        t += h
        r = math.dist(pos[0], pos[1])
        if r < best:
            best, tbest = r, t
    return best, tbest


def pair(sp_a, sp_b, off, speed=1.0):
    return [
        {"species": sp_a, "pos": [3.0, 5.0], "vel": [speed, 0.0]},
        {"species": sp_b, "pos": [5.0, 5.0 + off], "vel": [-speed, 0.0]},
    ]


def write(idx, account, purpose, particles, duration, dt, instruments, cites=None):
    rid = f"2026-12-29/r2/lab-c/{idx:03d}"
    doc = {
        "request_id": rid,
        "lab": "lab-c",
        "account": account,
        "purpose": purpose[:500],
    }
    if cites:
        doc["cites_paper"] = cites
    doc["setup"] = {"particles": particles, "duration": duration, "sample_dt": dt}
    doc["instruments"] = instruments
    os.makedirs(REQ_DIR, exist_ok=True)
    with open(os.path.join(REQ_DIR, f"{idx:03d}.json"), "w") as fh:
        json.dump(doc, fh, indent=2)
        fh.write("\n")
    cost = 1 + 0.02 * len(particles) * duration
    return rid, cost


# ---- research account: grazing sweep (2 particles, T 4, dt 0.01) ----
GRAZE_T = 4.0
GRAZE_DT = 0.01
research = [
    (1, "A-B attractive, offset 0.4", pair("A", "B", 0.4), "capture (min sep < 0.25)", "scatter (min sep > 0.5)"),
    (2, "A-B attractive, offset 0.6", pair("A", "B", 0.6), "capture (min sep < 0.25)", "scatter (min sep > 0.5)"),
    (3, "A-B attractive, offset 1.0", pair("A", "B", 1.0), "capture (min sep < 0.25)", "scatter (min sep > 0.5)"),
    (4, "A-B attractive, offset 1.2", pair("A", "B", 1.2), "capture (min sep < 0.3; law C is 0.265, borderline)", "scatter (min sep > 0.5)"),
    (5, "A-B attractive, offset 1.5 (boundary mapping, no pre-registered capture claim)", pair("A", "B", 1.5), "none", "none"),
    (6, "A-A attractive, offset 0.8 (same-species grazing)", pair("A", "A", 0.8), "capture (min sep < 0.25)", "scatter (min sep > 0.5)"),
    (7, "B-B attractive, offset 0.8 (weakest attractive product, qB^2 = 0.25)", pair("B", "B", 0.8), "law C min sep as computed", "scatter (min sep > 0.5)"),
    (8, "C-C attractive, offset 0.8 (light mass 0.42, qC^2 = 0.25)", pair("C", "C", 0.8), "law C min sep as computed", "scatter (min sep > 0.5)"),
    (9, "A-C repulsive control, offset 0.8 (law C predicts scatter, no capture)", pair("A", "C", 0.8), "min sep stays above 0.8", "capture (min sep < 0.25)"),
]

for idx, label, parts, cap, fals in research:
    pred_min, pred_t = law_c_min_sep(parts, GRAZE_T)
    purpose = (
        f"Grazing sweep, {label}. Law C predicts min sep {pred_min:.3f} at t {pred_t:.2f}. "
        f"Pre-registered outcome: {cap}. Falsifier: {fals}. Tests whether attractive short-range "
        "pairs capture or scatter at impact offset (H-grazing)."
    )
    rid, cost = write(idx, "research", purpose, parts, GRAZE_T, GRAZE_DT, ["tracker", "census"])
    print(rid, f"cost {cost:.2f}", f"law C min sep {pred_min:.3f} t {pred_t:.2f}", label)

# ---- review account: P-0057 (lab-keystone) in-domain runs ----
# Domain: species A, B, C; 1 to 4 particles; all pairwise initial seps in [3.5, 9]; any velocity; T <= 30.
REVIEW_T = 30.0
REVIEW_DT = 0.02
review = [
    (10, [
        {"species": "A", "pos": [1.0, 1.0], "vel": [0.9, 0.4]},
        {"species": "B", "pos": [5.0, 1.5], "vel": [-0.5, 0.8]},
        {"species": "C", "pos": [2.0, 5.5], "vel": [0.6, -0.7]},
        {"species": "A", "pos": [6.5, 6.5], "vel": [-0.8, -0.5]},
    ], "4 mixed moving particles (A, B, C, A), pair seps 4.0 to 7.8, T 30. Tests a mixed crowd and wall bounces inside P-0057's domain."),
    (11, [
        {"species": "A", "pos": [3.0, 3.0], "vel": [1.0, 0.2]},
        {"species": "A", "pos": [7.0, 3.0], "vel": [-1.0, 0.2]},
        {"species": "B", "pos": [3.0, 7.0], "vel": [0.2, -1.0]},
        {"species": "C", "pos": [7.0, 7.0], "vel": [-0.2, -1.0]},
    ], "4 particles (A, A, B, C) converging on the chamber centre, pair seps 4.0 to 5.7, T 30. Tests the late-time bound when the claim's own close approaches (below 2.5) occur."),
    (12, [
        {"species": "B", "pos": [2.0, 8.0], "vel": [0.7, -0.4]},
        {"species": "B", "pos": [6.0, 2.0], "vel": [-0.5, 0.6]},
        {"species": "C", "pos": [8.0, 8.0], "vel": [-0.2, -0.9]},
    ], "3 moving particles (B, B, C), pair seps 6.0 to 7.2, T 30. Attractive B-B pair plus C in the domain's crowd range."),
    (13, [
        {"species": "A", "pos": [3.0, 5.0], "vel": [0.5, 0.0]},
        {"species": "A", "pos": [6.6, 5.0], "vel": [-0.5, 0.0]},
    ], "Two A particles at sep 3.6 closing at relative speed 1.0 (attractive pair, edge of separation range), T 30. Tests whether the claim survives a contact that the law does not describe."),
    (14, [
        {"species": "A", "pos": [0.5, 0.5], "vel": [0.9, 0.0]},
        {"species": "B", "pos": [8.5, 0.5], "vel": [-0.6, 0.5]},
    ], "A-B pair at sep 8.0 (near the top of r_range), moving, T 30. Tests a long run at large separation with a wall bounce."),
]

for idx, parts, label in review:
    purpose = (
        f"Review of P-0057 (lab-keystone). In-domain run, {len(parts)} particles, species "
        f"{','.join(p['species'] for p in parts)}, all pair seps in [3.5, 9], T 30. {label} "
        "Scored as full-run RMSE/L against P-0057's predict(); bar 3 x 0.6 = 1.8."
    )
    rid, cost = write(idx, "review", purpose, parts, REVIEW_T, REVIEW_DT, ["tracker"], cites="P-0057")
    print(rid, f"review cost {cost:.2f}", label[:50])
