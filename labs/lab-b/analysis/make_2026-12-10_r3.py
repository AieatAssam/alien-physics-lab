"""Round-3 (2026-12-10) lab-b requests with lawlib pre-registered predictions.

Run: python3 -I make_2026-12-10_r3.py <repo_root>
Writes out/requests/2026-12-10/r3/lab-b/NNN.json and prints pre-run predicted min separations.
"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lawlib

root = sys.argv[1]
OUT = os.path.join(root, "out/requests/2026-12-10/r3/lab-b")
os.makedirs(OUT, exist_ok=True)
DT = 0.05


def pair_circ(sa, sb, r, cx=5.0, cy=5.0, vertical=False, scale=1.0):
    """Circular pair about COM (cx, cy); each particle's speed from its own acceleration (lawlib flat K)."""
    qa, qb = lawlib.Q[sa], lawlib.Q[sb]
    ma, mb = lawlib.M[sa], lawlib.M[sb]
    F = abs(qa * qb) * lawlib.K(r) / r ** lawlib.P
    da = r * mb / (ma + mb)
    db = r - da
    va = math.sqrt(F / ma * da) * scale
    vb = math.sqrt(F / mb * db) * scale
    if not vertical:
        pos = [[cx - da, cy], [cx + db, cy]]
        vel = [[0.0, -va], [0.0, vb]]
    else:
        pos = [[cx, cy - da], [cx, cy + db]]
        vel = [[va, 0.0], [-vb, 0.0]]
    return pos, vel


reqs = []


def add(idx, account, purpose, parts, duration, cites=None):
    rid = f"2026-12-10/r3/lab-b/{idx:03d}"
    d = {"request_id": rid, "lab": "lab-b", "account": account, "purpose": purpose,
         "setup": {"particles": [{"species": s, "pos": p, "vel": v} for s, p, v in parts],
                   "duration": duration, "sample_dt": DT},
         "instruments": ["tracker"]}
    if cites:
        d["cites_paper"] = cites
    reqs.append(d)


# 001: A-A circular, r0 = 7, horizontal: A self-coupling at long duration (q_A^2 = 1, m_A = 1)
p, v = pair_circ("A", "A", 7.0)
add(1, "research", "A-A circular pair, r0=7, T=30: tests the A self-coupling (q^2=1, m=1) at long duration. "
    "If it drifts like 2026-12-10/r2/001 (A-B), the drift is A-specific; if it holds, it is mixed-species.",
    [("A", p[0], v[0]), ("A", p[1], v[1])], 30.0)

# 002: C-C circular, r0 = 7, horizontal: C mass (0.42) with B-B-like coupling (q^2 = 0.25)
p, v = pair_circ("C", "C", 7.0)
add(2, "research", "C-C circular pair, r0=7, T=30: tests the C mass (0.42) at long duration. "
    "Compares to 2026-12-10/r2/006 (B-B, holds).",
    [("C", p[0], v[0]), ("C", p[1], v[1])], 30.0)

# 003: A-B circular, r0 = 7, rotated 90 deg about COM (5,5): replicate of r2/001 (orientation + noise)
p, v = pair_circ("A", "B", 7.0, vertical=True)
add(3, "research", "A-B circular, r0=7, COM (5,5), rotated 90 deg vs 2026-12-10/r2/001: replicate for "
    "orientation and noise dependence of the A-B long-run drift.",
    [("A", p[0], v[0]), ("B", p[1], v[1])], 30.0)

# 004: B-B-B equilateral side 7.5, rigid rotation speed (as r2/003) but particle 0 speed +5%: non-rigid 3-body test
side = 7.5
R = side / math.sqrt(3)
pts = [[5 + R * math.cos(t), 5 + R * math.sin(t)]
       for t in [math.pi / 2, math.pi / 2 + 2 * math.pi / 3, math.pi / 2 + 4 * math.pi / 3]]
w = 0.491268 / R
vels = [[-w * (q[1] - 5), w * (q[0] - 5)] for q in pts]
vels[0] = [vels[0][0] * 1.05, vels[0][1] * 1.05]
add(4, "research", "B-B-B equilateral side 7.5, rigid-rotation speed with particle 0 at +5%: non-rigid three-body "
    "test, B only, no rigid symmetry. Pre-run lawlib minimum separation 7.1.",
    [("B", pts[0], vels[0]), ("B", pts[1], vels[1]), ("B", pts[2], vels[2])], 30.0)

# 005: A-C repulsive pair at rest, gap 3.0, T=30 (extends r2/005 from T=15)
add(5, "research", "A-C repulsive pair at rest, gap 3.0, T=30 (extends 2026-12-10/r2/005 from T=15): "
    "long-duration check of the repulsive mixed channel with walls.",
    [("A", [3.5, 5.0], [0.0, 0.0]), ("C", [6.5, 5.0], [0.0, 0.0])], 30.0)

# 006: review of P-0046 at its upper edge: B-B eccentric, r0 = 9.0, tangential 1.1 x circular, T = 15
p, v = pair_circ("B", "B", 9.0)
v = [[v[0][0], v[0][1] * 1.1], [v[1][0], v[1][1] * 1.1]]
add(6, "review", "P-0046 review: B-B eccentric pair at r0=9.0 (upper edge of the P-0046 domain), tangential 1.1 x "
    "circular, T=15 (cost 1.6 of the 1.8 remaining review credits).",
    [("B", p[0], v[0]), ("B", p[1], v[1])], 15.0, cites="P-0046")

for r in reqs:
    with open(os.path.join(OUT, r["request_id"].split("/")[-1] + ".json"), "w") as f:
        json.dump(r, f, indent=2)
    parts = r["setup"]["particles"]
    pos0 = [p["pos"] for p in parts]; vel0 = [p["vel"] for p in parts]; sp = [p["species"] for p in parts]
    times = [round(i * DT, 9) for i in range(int(round(r["setup"]["duration"] / DT)) + 1)]
    pred = lawlib.simulate(pos0, vel0, sp, times, "flat")
    mins = min(math.dist(pp[a], pp[b]) for pp in pred for a in range(len(pp)) for b in range(a + 1, len(pp)))
    cost = 1 + 0.02 * len(parts) * r["setup"]["duration"]
    print(r["request_id"], r["account"], "".join(sp), "T", r["setup"]["duration"],
          f"cost {cost:.2f}", f"pred_min_sep {mins:.3f}")
