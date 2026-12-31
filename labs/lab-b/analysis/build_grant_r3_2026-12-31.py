"""Icarus (lab-b) grant batch, round 3, 2026-12-31. Builds 20 grant-account requests (116 of 120 credits).
Geometries: G1 = round-1 proposal (min sep ~0.73); G2 = contact cluster (min sep 0.5); G3 = spread crowd (min sep 0.95).
All 8 particles, A/B/C mixed, all moving, T 30, sample_dt 0.02, tracker + census."""
import json, math, os, sys

ROOT = sys.argv[1]
G = {
 "G1": [("A",(4.0,5.0),(0.5,0.0)),("B",(4.8,5.1),(-0.3,0.2)),("C",(5.3,4.4),(0.0,0.4)),("A",(4.5,4.0),(0.2,-0.3)),
        ("B",(3.6,4.3),(-0.4,0.1)),("C",(5.0,5.8),(0.1,-0.2)),("A",(6.0,5.2),(-0.2,-0.1)),("B",(3.8,5.9),(0.3,0.3))],
 "G2": [("A",(5.0,5.0),(0.4,0.1)),("B",(5.5,5.0),(-0.3,0.3)),("C",(5.25,5.45),(0.0,-0.4)),("A",(4.4,4.5),(0.2,0.5)),
        ("B",(4.6,5.5),(0.1,-0.2)),("C",(5.9,4.3),(-0.5,0.1)),("A",(6.2,5.6),(-0.2,-0.3)),("B",(4.1,5.0),(0.3,0.0))],
 "G3": [("A",(2.0,2.0),(0.6,0.2)),("B",(3.0,2.2),(-0.5,0.4)),("C",(7.5,7.0),(-0.3,-0.5)),("A",(7.8,7.9),(-0.2,-0.6)),
        ("B",(2.4,3.4),(0.2,-0.3)),("C",(8.5,2.5),(-0.7,0.3)),("A",(5.0,5.0),(0.1,0.9)),("B",(5.9,4.4),(-0.6,0.0))],
}
PLAN = [("G1", 7), ("G2", 7), ("G3", 6)]
DESC = {"G1": "round-1 proposal geometry", "G2": "contact cluster", "G3": "spread crowd with one pair at 0.95"}
idx = 0
for g, n in PLAN:
    parts = G[g]
    pos = [p[1] for p in parts]
    rmin = min(math.dist(pos[i], pos[j]) for i in range(8) for j in range(i + 1, 8))
    assert rmin < 1.0, (g, rmin)
    for rep in range(1, n + 1):
        idx += 1
        rid = f"2026-12-31/r3/lab-b/{idx:03d}"
        req = {
            "request_id": rid, "lab": "lab-b", "account": "grant",
            "purpose": (f"Icarus grant (round 3): {g} ({DESC[g]}), repeat {rep}/{n}. 8 mixed A/B/C particles, all moving, "
                        f"min initial separation {rmin:.2f}, T 30. Tests whether the P-0057 pair-sum law extends to 8 bodies "
                        f"at sub-1 spacing; a fixed input set gives run-to-run spread for the same geometry."),
            "setup": {
                "particles": [{"species": s, "pos": [x, y], "vel": [vx, vy]} for s, (x, y), (vx, vy) in parts],
                "duration": 30, "sample_dt": 0.02,
            },
            "instruments": ["tracker", "census"],
        }
        assert all(0 <= c <= 10 for p in req["setup"]["particles"] for c in p["pos"])
        path = os.path.join(ROOT, "out/requests/2026-12-31/r3/lab-b", f"{idx:03d}.json")
        json.dump(req, open(path, "w"), indent=1)
        print(rid, g, round(rmin, 3))
print("cost total =", round(idx * (1 + 0.02 * 8 * 30), 2))
