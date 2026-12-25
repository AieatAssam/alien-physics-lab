"""Lab-a round 3 (2026-12-25) research requests. Research account, 32.64 credits left, k = 0.02.
Designs: repulsive pairs at rest, T 8, separation 1.0 and 2.0 (A-C, B-C), each run twice.
Pre-registered discrimination: H1 vs H2 (K x0.6 below r=5) predicted RMSE/L difference per design.
Run: python3 -I make_requests_2026-12-25_r3.py <repo_root>
"""
import json, os, sys, math

ROOT = sys.argv[1]
OUT = os.path.join(ROOT, "out/requests/2026-12-25/r3/lab-a")
os.makedirs(OUT, exist_ok=True)

DESIGNS = [
    # (id, species1, species2, x1, x2, T, purpose)
    ("001", "A", "C", 4.5, 5.5, 8.0, "Repulsive A-C at rest, sep 1.0, T 8: tests the 1-5 range of the repulsive K over a full cycle (H1 vs H2)."),
    ("002", "B", "C", 4.5, 5.5, 8.0, "Repulsive B-C at rest, sep 1.0, T 8: tests the 1-5 range of the repulsive K over a full cycle (H1 vs H2)."),
    ("003", "A", "C", 4.0, 6.0, 8.0, "Repulsive A-C at rest, sep 2.0, T 8: mid-range repulsive shape over a full cycle."),
    ("004", "B", "C", 4.0, 6.0, 8.0, "Repulsive B-C at rest, sep 2.0, T 8: mid-range repulsive shape over a full cycle."),
    ("005", "A", "C", 4.5, 5.5, 8.0, "Repeat of 001 (noise and repeatability check)."),
    ("006", "B", "C", 4.5, 5.5, 8.0, "Repeat of 002 (noise and repeatability check)."),
    ("007", "A", "C", 4.0, 6.0, 8.0, "Repeat of 003 (noise and repeatability check)."),
    ("008", "B", "C", 4.0, 6.0, 8.0, "Repeat of 004 (noise and repeatability check)."),
]

def particles(sp1, sp2, x1, x2):
    return [{"species": sp1, "pos": [x1, 5.0], "vel": [0.0, 0.0]},
            {"species": sp2, "pos": [x2, 5.0], "vel": [0.0, 0.0]}]

def cost(n, T, k=0.02):
    return 1 + k * n * T

total = 0.0
for rid, s1, s2, x1, x2, T, purpose in DESIGNS:
    req = {
        "request_id": f"2026-12-25/r3/lab-a/{rid}",
        "lab": "lab-a",
        "account": "research",
        "purpose": purpose,
        "setup": {"particles": particles(s1, s2, x1, x2), "duration": T, "sample_dt": 0.01},
        "instruments": ["tracker"],
    }
    with open(os.path.join(OUT, rid + ".json"), "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")
    total += cost(2, T)
print("filed", len(DESIGNS), "estimated cost", round(total, 2))
