"""Write Keystone round-3 (2026-12-09) research requests. Pair-table test design:
001-003 pairs at rest, separation 1.3 (B-A, B-C, A-A); 004 A-B-C triangle side 1.3 at rest;
005/006 subsets of 2026-12-08 r3/007 with one particle removed (006 drops A0, 005 keeps only A0,B1);
007 B-A pair at rest, separation 2.0 (r-scaling). Costs are 1 + 0.02*N*T (about 7.3 total)."""
import json, os, sys
out = sys.argv[1]
d = os.path.join(out, "requests", "2026-12-09", "r3", "lab-keystone")
os.makedirs(d, exist_ok=True)
def rq(n, purpose, parts, T, dt):
    req = {
        "request_id": f"2026-12-09/r3/lab-keystone/{n:03d}",
        "lab": "lab-keystone",
        "account": "research",
        "purpose": purpose,
        "setup": {
            "particles": [{"species": s, "pos": list(p), "vel": list(v)} for s, p, v in parts],
            "duration": T, "sample_dt": dt},
        "instruments": ["tracker"],
    }
    json.dump(req, open(os.path.join(d, f"{n:03d}.json"), "w"), indent=2)
    print(n, "cost", 1 + 0.02*len(parts)*T)
R = [(0.0, 0.0)]
rq(1, "Research (lab-keystone): B-A pair at rest, separation 1.3, centred (5,5), T 0.6. Early-time pair constant for B on A and A on B at r 1.3 (table: 7.33 and 5.39 magnitude/r^2.5).",
   [("B", (4.35, 5.0), (0.0, 0.0)), ("A", (5.65, 5.0), (0.0, 0.0))], 0.6, 0.01)
rq(2, "Research (lab-keystone): B-C pair at rest, separation 1.3, centred (5,5), T 0.6. Early-time B-C constants at r 1.3 (table: -4.32 on B, -7.31 on C).",
   [("B", (4.35, 5.0), (0.0, 0.0)), ("C", (5.65, 5.0), (0.0, 0.0))], 0.6, 0.01)
rq(3, "Research (lab-keystone): A-A pair at rest, separation 1.3, centred (5,5), T 0.6. Early-time A-A constant at r 1.3 (table: 11.3).",
   [("A", (4.35, 5.0), (0.0, 0.0)), ("A", (5.65, 5.0), (0.0, 0.0))], 0.6, 0.01)
rq(4, "Research (lab-keystone): A, B, C equilateral triangle, side 1.3, at rest, centred (5,5), T 0.6. Three-body additivity test of the pair table at contact-free range.",
   [("A", (5.0, 5.751), (0.0, 0.0)), ("B", (4.35, 4.437), (0.0, 0.0)), ("C", (5.65, 4.437), (0.0, 0.0))], 0.6, 0.01)
rq(5, "Research (lab-keystone): 2026-12-08 r3/007 initial state restricted to A (3.0,3.0) and B (4.2,3.0), T 1.5. Pair-only prediction for the B-A part of the four-body run.",
   [("A", (3.0, 3.0), (0.3, 0.1)), ("B", (4.2, 3.0), (0.0, 0.3))], 1.5, 0.01)
rq(6, "Research (lab-keystone): 2026-12-08 r3/007 initial state with the first A removed (B, C, A), T 1.5. Tests whether the table holds when one partner is dropped from the crowd.",
   [("B", (4.2, 3.0), (0.0, 0.3)), ("C", (3.6, 4.1), (-0.2, -0.1)), ("A", (4.6, 4.3), (0.2, -0.2))], 1.5, 0.01)
rq(7, "Research (lab-keystone): B-A pair at rest, separation 2.0, centred (5,5), T 1.5. Separation scaling of the B-A law.",
   [("B", (4.0, 5.0), (0.0, 0.0)), ("A", (6.0, 5.0), (0.0, 0.0))], 1.5, 0.01)
