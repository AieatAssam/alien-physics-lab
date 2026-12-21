import json, math, sys
from pathlib import Path

root = Path(sys.argv[1])
outdir = root / "out/requests/2026-12-21/r3/lab-c"
outdir.mkdir(parents=True, exist_ok=True)

def P(sp, x, y, vx=0.0, vy=0.0):
    return {"species": sp, "pos": [x, y], "vel": [vx, vy]}

def ring(n, radius, species, omega_t, cx=5.0, cy=5.0):
    out = []
    for k in range(n):
        th = 2 * math.pi * k / n
        x, y = cx + radius * math.cos(th), cy + radius * math.sin(th)
        out.append(P(species[k], round(x, 6), round(y, 6),
                     round(-omega_t * math.sin(th), 6), round(omega_t * math.cos(th), 6)))
    return out

s3 = math.sqrt(3)
reqs = [
 ("A-C repulsive pair at rest, separation 1.0, T 3 (pre-registered short-range test, grant pitch, unfunded so run on research). "
  "Bar: t<=1 RMSE/L <= 0.01 supports flat K below 1.5 for A-C; > 0.05 means the A-C table needs a node at r 1.0. Tracker dt 0.01.",
  [P("A", 4.5, 5.0), P("C", 5.5, 5.0)], 3.0, 0.01),
 ("A-C repulsive pair at rest, separation 0.6 along x, T 3. Brackets the A-C floor below the 1.0 test. "
  "Bar as the 1.0 test: t<=1 RMSE/L <= 0.01 supports flat K at 0.6; > 0.05 means a node is needed below 1.0. Tracker dt 0.01.",
  [P("A", 4.7, 5.0), P("C", 5.3, 5.0)], 3.0, 0.01),
 ("B-C repulsive pair at rest, separation 0.5 along x, T 3. Closest B-C test (008 and 009 were 0.97 and 0.73). "
  "Bar: t<=1 RMSE/L <= 0.01 supports flat K for B-C below 1.5. Tracker dt 0.01.",
  [P("B", 4.75, 5.0), P("C", 5.25, 5.0)], 3.0, 0.01),
 ("Clean in-domain 4-body, moving, mixed species A,B,C,B. Square of side 6, every pair in [6, 8.5]. Tests H-nocontact-multibody: "
  "if no pair comes within 2.5 the pair-sum law should hold at RMSE/L <= 0.12 (P-0052 clean bound). A clean run above 0.12 falsifies the multi-body pair-sum pre-contact. Tracker dt 0.05.",
  [P("A", 2.0, 2.0, 0.1, 0.0), P("B", 8.0, 2.0, 0.0, 0.1), P("C", 8.0, 8.0, -0.1, 0.0), P("B", 2.0, 8.0, 0.0, -0.1)], 10.0, 0.05),
 ("Clean moving 3-body triangle, side 6, species A,B,C, duration 30 (exam maximum). Tests whether the three-body pair-sum holds at long duration "
  "when no pair comes within 2.5. Clean runs above 0.12 RMSE/L count against the multi-body law. Tracker dt 0.05.",
  [P("A", 2.0, 2.0, 0.1, 0.0), P("B", 8.0, 2.0, 0.0, 0.1), P("C", 5.0, round(2.0 + 3 * s3, 6), -0.1, -0.1)], 30.0, 0.05),
 ("Crowd: 8 particles on a ring of radius 1.6 about (5,5) (nearest neighbour about 1.2), species A,B,C,A,B,C,A,B, tangential speed 0.3. "
  "Tests the 8-body pair-sum law at exam-typical separations. Bar: t<=1 RMSE/L <= 0.05 for the pooled runs; a larger error means the short-range pair force is off in crowds. Tracker dt 0.05.",
  ring(8, 1.6, ["A", "B", "C", "A", "B", "C", "A", "B"], 0.3), 10.0, 0.05),
 ("Crowd at maximum duration: 8 particles on a ring of radius 2.5 (nearest neighbour about 1.9), species C,B,A,C,B,A,C,B, tangential 0.15, T 30. "
  "Tests long-duration crowd behaviour; split by min separation (clean vs contact). Tracker dt 0.05.",
  ring(8, 2.5, ["C", "B", "A", "C", "B", "A", "C", "B"], 0.15), 30.0, 0.05),
 ("Exam-style triad: A and C repulsive pair at separation 1.0 with B moving in from 2.06 away (velocity -0.2 in y). T 5. "
  "Tests the three-body term before contact (t<=1) in a short-range mixed triad. Tracker dt 0.01.",
  [P("A", 4.5, 5.0), P("C", 5.5, 5.0), P("B", 5.0, 7.0, 0.0, -0.2)], 5.0, 0.01),
 ("Loose 5-body mixed cluster, species A,B,C,A,B, moving at 0.05 to 0.1, separations 1.2 to 2.3 (some pairs below 1.5). T 10. "
  "Tests a mid-density multi-body run in domain. Tracker dt 0.05.",
  [P("A", 3.0, 3.0, 0.1, 0.0), P("B", 4.2, 3.1, 0.0, 0.1), P("C", 3.4, 4.3, -0.1, 0.0),
   P("A", 2.2, 4.6, 0.0, -0.1), P("B", 4.6, 5.2, 0.05, 0.05)], 10.0, 0.05),
 ("Clean 4-body square corners at (1.5,1.5),(7.5,1.5),(1.5,7.5),(7.5,7.5), species A,B,C,A, slow motion 0.05, duration 30. "
  "Long-duration clean 4-body test. Bar as the 4-body clean test: clean runs above 0.12 RMSE/L falsify the multi-body pair-sum. Tracker dt 0.05.",
  [P("A", 1.5, 1.5, 0.05, 0.0), P("B", 7.5, 1.5, 0.0, 0.05), P("C", 1.5, 7.5, 0.0, -0.05), P("A", 7.5, 7.5, -0.05, 0.0)], 30.0, 0.05),
 ("Hexagon of 6 particles, radius 2.5 about (5,5), species A,B,C,A,B,C, tangential 0.15, T 20. Mid-size crowd at exam-typical duration. Tracker dt 0.05.",
  ring(6, 2.5, ["A", "B", "C", "A", "B", "C"], 0.15), 20.0, 0.05),
 ("Close B-C repulsive pair at separation 0.8 with A approaching from above (velocity -0.1 in y), T 10. Tests the B-C short-range "
  "law in a moving triad. Tracker dt 0.05.",
  [P("B", 4.6, 5.0), P("C", 5.4, 5.0), P("A", 5.0, 7.5, 0.0, -0.1)], 10.0, 0.05),
 ("Ring of 8 particles, radius 2.5 about (5,5), species C,B,A,C,B,A,C,B, tangential 0.1, T 10. Species permutation of the T 30 crowd run; "
  "checks whether the crowd error depends on species order. Tracker dt 0.05.",
  ring(8, 2.5, ["C", "B", "A", "C", "B", "A", "C", "B"], 0.1), 10.0, 0.05),
]

def cost(req):
    return 1 + 0.02 * len(req[1]) * req[2]

total = 0.0
written = []
for i, (purpose, parts, dur, dt) in enumerate(reqs, start=1):
    assert len(purpose) <= 500, (i, len(purpose))
    for p in parts:
        assert 0 <= p["pos"][0] <= 10 and 0 <= p["pos"][1] <= 10, (i, p)
    for a in range(len(parts)):
        for b in range(a + 1, len(parts)):
            d = math.dist(parts[a]["pos"], parts[b]["pos"])
            assert d > 0.1, (i, a, b, d)
    rid = f"2026-12-21/r3/lab-c/{i:03d}"
    obj = {
        "request_id": rid,
        "lab": "lab-c",
        "account": "research",
        "purpose": purpose,
        "setup": {"particles": parts, "duration": dur, "sample_dt": dt},
        "instruments": ["tracker"],
    }
    assert dur / dt <= 2000
    c = (1 + 0.02 * len(parts) * dur)
    total += c
    (outdir / f"{i:03d}.json").write_text(json.dumps(obj, indent=2) + "\n")
    written.append((rid, len(parts), dur, round(c, 2)))

for w in written:
    print(*w)
print("total cost", round(total, 2))

try:
    import jsonschema
    schema = json.loads((root / "protocol/request.schema.json").read_text())
    for f in sorted(outdir.glob("*.json")):
        jsonschema.validate(json.loads(f.read_text()), schema)
    print("schema ok", len(list(outdir.glob('*.json'))))
except ImportError:
    print("jsonschema not installed; schema not checked")
