"""Round 3 (2026-12-26) requests for lab-a (Plumbline). Research: 001-007. Review of P-0055: 008-013.
Writes out/requests/2026-12-26/r3/lab-a/NNN.json and checks review runs are in P-0055's domain."""
import json, math, os, sys
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/tools")
from domain import in_domain
import jsonschema

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
OUT = "/home/runner/work/alien-physics-lab/alien-physics-lab/out/requests/2026-12-26/r3/lab-a"
os.makedirs(OUT, exist_ok=True)
schema = json.load(open(f"{REPO}/protocol/request.schema.json"))
P55 = {"species": ["A", "B", "C"], "r_range": [3.5, 9.0], "max_particles": 4}

def P(sp, x, y, vx=0.0, vy=0.0):
    return {"species": sp, "pos": [round(x, 6), round(y, 6)], "vel": [round(vx, 6), round(vy, 6)]}

reqs = {}
def add(n, account, purpose, parts, T, dt, cites=None):
    r = {"request_id": f"2026-12-26/r3/lab-a/{n:03d}", "lab": "lab-a", "account": account,
         "purpose": purpose, "setup": {"particles": parts, "duration": T, "sample_dt": dt},
         "instruments": ["tracker"]}
    if cites: r["cites_paper"] = cites
    reqs[n] = r

# --- Research account ---
# 2x2 layout of four pairs at rest: AC, BC repulsive; AB, AA attractive (grant design, now research)
def quad(sep):
    h = sep / 2
    return [P("A", 2.5 - h, 2.5), P("C", 2.5 + h, 2.5),
            P("B", 7.5 - h, 2.5), P("C", 7.5 + h, 2.5),
            P("A", 2.5 - h, 7.5), P("B", 2.5 + h, 7.5),
            P("A", 7.5 - h, 7.5), P("A", 7.5 + h, 7.5)]
add(1, "research", "2x2 chamber, four pairs at rest (AC, BC, AB, AA), sep 1.0, T 2. Tests repulsive shape at sep 1 and pair locality.", quad(1.0), 2.0, 0.01)
add(2, "research", "Repeat of 001 (2x2 sep 1.0, T 2) to check run-to-run agreement.", quad(1.0), 2.0, 0.01)
add(3, "research", "2x2 chamber, four pairs at rest, sep 0.6, T 1. Sub-1 floor and same-species short-range test.", quad(0.6), 1.0, 0.01)
add(4, "research", "Repeat of 003 (2x2 sep 0.6, T 1).", quad(0.6), 1.0, 0.01)
add(5, "research", "Single free particle, species C, T 30. Closes the duration gap for species C in P-0056.", [P("C", 4.0, 4.0, 1.5, 3.8)], 30.0, 0.03)
add(6, "research", "Repeat of 005 (single C, T 30).", [P("C", 4.0, 4.0, 1.5, 3.8)], 30.0, 0.03)
add(7, "research", "Moving repulsive A-C pair, sep 1.5, tangential velocities, T 4. Tests repulsive shape at 1.5 with motion.", [P("A", 4.25, 5.0, 0.0, 0.3), P("C", 5.75, 5.0, 0.0, -0.3)], 4.0, 0.01)

# --- Review account: runs against P-0055 (all must be in its domain) ---
C = (5.0, 5.0)
# square side 3.6, mixed A,B,C,A, spinning CCW at tangential speed 0.6
h = 1.8; R = h * math.sqrt(2); s = 0.6
corners = [("A", -h, -h), ("B", h, -h), ("C", h, h), ("A", -h, h)]
sq = []
for sp, dx, dy in corners:
    rr = math.hypot(dx, dy)
    sq.append(P(sp, C[0] + dx, C[1] + dy, s * (-dy) / rr, s * dx / rr))
add(8, "review", "Four-particle square, side 3.6, mixed A,B,C,A, spinning. Multi-body test at P-0055's floor (pairs 3.6 and 5.1), T 20.", sq, 20.0, 0.02, "P-0055")
add(9, "review", "Repeat of 008 (four-particle spinning square, T 20).", sq, 20.0, 0.02, "P-0055")
# triangle side 3.6, mixed A,B,C, spinning CCW at tangential speed 0.6
Rt = 3.6 / math.sqrt(3); w = 0.6 / Rt
tri = []
for sp, ang in [("A", 90), ("B", 210), ("C", 330)]:
    a = math.radians(ang); dx, dy = Rt * math.cos(a), Rt * math.sin(a)
    tri.append(P(sp, C[0] + dx, C[1] + dy, w * (-dy), w * dx))
add(10, "review", "Three-particle triangle, side 3.6, mixed A,B,C, spinning, T 30. Exam-length multi-body run at P-0055's 3.5 floor.", tri, 30.0, 0.03, "P-0055")
# A-B attractive pair at 3.6, mass-weighted COM at (5,5), circular-like orbit
mA, mB, d = 1.0, 0.72, 3.6
rA = d * mB / (mA + mB); rB = d - rA
K36 = 18.255; F = 0.5 * K36 / d ** 2.5; arel = F * (1 / mA + 1 / mB); vrel = math.sqrt(d * arel)
om = vrel / d
ab = [P("A", C[0] - rA, C[1], 0.0, -om * rA), P("B", C[0] + rB, C[1], 0.0, om * rB)]
add(11, "review", "Attractive A-B pair at sep 3.6 in a near-circular orbit about the COM, T 30. Tests the 3.5 floor for an attractive pair over a long run.", ab, 30.0, 0.03, "P-0055")
# A-A attractive pair at 3.6, tangential, COM at (5,5)
F = 1.0 * K36 / d ** 2.5; arel = F * 2.0; vrel = math.sqrt(d * arel); om = vrel / d
aa = [P("A", C[0] - d / 2, C[1], 0.0, -om * d / 2), P("A", C[0] + d / 2, C[1], 0.0, om * d / 2)]
add(12, "review", "Attractive A-A pair at sep 3.6, tangential (orbit-like), T 20. Same-species attractive pair at the floor.", aa, 20.0, 0.02, "P-0055")
# C-C circular at sep 6, equal masses, COM at (5,5), speed 0.58 each
K6 = 16.617; F = 0.25 * K6 / 6.0 ** 2.5; arel = F * (2 / 0.42); vrel = math.sqrt(6.0 * arel); v = vrel / 2
cc = [P("C", 2.0, 5.0, 0.0, -v), P("C", 8.0, 5.0, 0.0, v)]
add(13, "review", "C-C circular pair at sep 6, T 30. Same-species long run, the case where lab-a's earlier research runs gave RMSE/L 0.15 to 0.20.", cc, 30.0, 0.03, "P-0055")

total_r = total_v = 0.0
for n, r in reqs.items():
    jsonschema.validate(r, schema)
    N = len(r["setup"]["particles"]); T = r["setup"]["duration"]
    cost = 1 + 0.02 * N * T
    if r["account"] == "review":
        total_v += cost
        assert in_domain(P55, r["setup"]), f"{n} outside P-0055 domain"
    else:
        total_r += cost
    assert T / r["setup"]["sample_dt"] <= 2000
    with open(f"{OUT}/{n:03d}.json", "w") as f:
        json.dump(r, f, indent=2); f.write("\n")
    print(n, r["account"], N, T, round(cost, 2))
print("research cost", round(total_r, 2), "review cost", round(total_v, 2))
