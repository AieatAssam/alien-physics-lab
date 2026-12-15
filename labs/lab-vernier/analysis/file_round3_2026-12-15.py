"""File round 3 (2026-12-15) requests for lab-vernier. Usage: python3 -I file_round3_2026-12-15.py <out_root>
Grant run 001 is the tonight's proposal experiment (8 mixed particles at rest, two rows of four at spacing 2.5, T 5).
Research runs 002-010 test the pair-sum law where pairs are validated (sep >= 3), same-species pairs, and a close A-B pair.
Cost = 1 + 0.02 * particles * duration (notebook). sample_dt = duration / 2000 (samples are free).
"""
import json, math, os, sys

out = sys.argv[1]
DATE, RND, LAB = "2026-12-15", "r3", "lab-vernier"
d = os.path.join(out, "requests", DATE, RND, LAB)
os.makedirs(d, exist_ok=True)


def P(sp, pos, vel=(0.0, 0.0)):
    return {"species": sp, "pos": [float(pos[0]), float(pos[1])], "vel": [float(vel[0]), float(vel[1])]}


def req(n, account, purpose, parts, T):
    rid = f"{DATE}/{RND}/{LAB}/{n:03d}"
    doc = {"request_id": rid, "lab": LAB, "account": account, "purpose": purpose,
           "setup": {"particles": parts, "duration": float(T), "sample_dt": round(T / 2000.0, 9)},
           "instruments": ["tracker"]}
    assert 1 <= len(parts) <= 16 and T <= 100
    cost = 1 + 0.02 * len(parts) * T
    with open(os.path.join(d, f"{n:03d}.json"), "w") as f:
        json.dump(doc, f, indent=2)
    print(f"{rid} account={account} n={len(parts)} T={T} cost={cost:.2f}")
    return cost


# 001 grant: tonight's proposal. Two rows of four at spacing 2.5, all at rest, mixed species.
g = [P("A", (1.25, 3.75)), P("B", (3.75, 3.75)), P("C", (6.25, 3.75)), P("A", (8.75, 3.75)),
     P("B", (1.25, 6.25)), P("C", (3.75, 6.25)), P("A", (6.25, 6.25)), P("B", (8.75, 6.25))]
req(1, "grant", "Tonight's grant (round 3): 8 mixed particles at rest, two rows of four at spacing 2.5, T 5. "
    "Is the crowd miss static or velocity-dependent? Static miss predicted by the 3-4 body failures at rest (r1 001-004).", g, 5.0)

# 002 3-body mixed triangle, side 3.5 (all pairs >= 3), at rest, T 5.
h = math.sqrt(3) / 2 * 3.5
tri = [(3.25, 3.0), (6.75, 3.0), (5.0, 3.0 + h)]
req(2, "research", "3-body A,B,C triangle side 3.5 at rest, T 5. Pair-sum test at separations where the pair law is validated.",
    [P("A", tri[0]), P("B", tri[1]), P("C", tri[2])], 5.0)

# 003 same triangle, moving (0.3 each, non-zero net momentum, no wall contact over T 5).
req(3, "research", "3-body A,B,C triangle side 3.5, moving at 0.3 (A +x, B +y, C -x-y), T 5. Motion test at separation >= 3.",
    [P("A", tri[0], (0.3, 0.0)), P("B", tri[1], (0.0, 0.3)), P("C", tri[2], (-0.3, -0.3))], 5.0)

# 004 4-body square side 3.5 (mixed A,B,C,B), at rest, T 5.
sq = [(3.25, 3.25), (6.75, 3.25), (6.75, 6.75), (3.25, 6.75)]
sqsp = ["A", "B", "C", "B"]
req(4, "research", "4-body mixed square side 3.5, at rest, T 5. Pair-sum at 4 bodies, separation >= 3.5.",
    [P(s, p) for s, p in zip(sqsp, sq)], 5.0)

# 005 same square, radial expansion 0.3 from centre (moving), T 5.
c = (5.0, 5.0)
rad = []
for s, p in zip(sqsp, sq):
    ux, uy = (p[0] - c[0]) / 2.45, (p[1] - c[1]) / 2.45
    rad.append(P(s, p, (0.3 * ux, 0.3 * uy)))
req(5, "research", "4-body mixed square side 3.5, radial expansion speed 0.3 about the centre, T 5. Motion test at 4 bodies.",
    rad, 5.0)

# 006 8-body: 3x3 grid at spacing 4.0 with the centre removed (all pairs >= 4), moving, T 5.
grid = [(x, y) for x in (1.0, 5.0, 9.0) for y in (1.0, 5.0, 9.0) if (x, y) != (5.0, 5.0)]
sp8 = ["A", "B", "C", "A", "B", "C", "A", "B"]
mv8 = []
for s, p in zip(sp8, grid):
    ux, uy = (p[0] - 5.0), (p[1] - 5.0)
    nrm = math.hypot(ux, uy)
    mv8.append(P(s, p, (0.15 * ux / nrm, 0.15 * uy / nrm)))
req(6, "research", "8-body mixed 3x3 grid minus centre at spacing 4.0 (min pair 4.0), radial speed 0.15, T 5. "
    "Tests pair-sum at 8 bodies, moving, separations >= 4.", mv8, 5.0)

# 007 same 8-body grid at rest, T 10 (long static run).
req(7, "research", "8-body mixed 3x3 grid minus centre at spacing 4.0, at rest, T 10. Long static run, same geometry as 006.",
    [P(s, p) for s, p in zip(sp8, grid)], 10.0)

# 008 A-B pair at sep 1.5 horizontal at rest, T 2 (close-range A-B law).
req(8, "research", "A-B pair at rest, sep 1.5 horizontal, T 2. Close-range A-B law between 1 and 2.",
    [P("A", (4.25, 5.0)), P("B", (5.75, 5.0))], 2.0)

# 009 A-B pair at sep 1.0 horizontal at rest, T 1.5 (contact-adjacent; core behaviour).
req(9, "research", "A-B pair at rest, sep 1.0 horizontal, T 1.5. Probes the close-range core (contact-adjacent).",
    [P("A", (4.5, 5.0)), P("B", (5.5, 5.0))], 1.5)

# 010 B-B pair at sep 3.0 horizontal, at rest, T 3 (same-species validation).
req(10, "research", "B-B pair at rest, sep 3.0 horizontal, T 3. Same-species pair at a validated-range separation.",
    [P("B", (3.5, 5.0)), P("B", (6.5, 5.0))], 3.0)

# 011 C-C pair at sep 3.0 horizontal, at rest, T 3.
req(11, "research", "C-C pair at rest, sep 3.0 horizontal, T 3. Same-species pair at a validated-range separation.",
    [P("C", (3.5, 5.0)), P("C", (6.5, 5.0))], 3.0)

# 012 A-A pair at sep 3.0 horizontal, at rest, T 3.
req(12, "research", "A-A pair at rest, sep 3.0 horizontal, T 3. Same-species pair at a validated-range separation.",
    [P("A", (3.5, 5.0)), P("A", (6.5, 5.0))], 3.0)
