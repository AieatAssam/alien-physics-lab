import json, os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab/out"
DATE, RND, LAB = "2026-12-30", "r2", "lab-b"

def particle(sp, pos, vel):
    return {"species": sp, "pos": pos, "vel": vel}

TRIO = [particle("A", [5.0, 5.0], [0.3, 0.0]),
        particle("B", [6.0, 5.0], [-0.2, 0.2]),
        particle("C", [5.5, 5.9], [0.0, -0.3])]

# Review runs against P-0058 (single free particle, specular walls).
# Chosen to hit the domain edges: corners, walls, rest, very fast, all species, T 30.
REVIEW = [
    ("A", [0.3, 9.7], [4.7, -3.1], "corner-adjacent start, many wall bounces"),
    ("B", [9.9, 0.15], [-6.2, 5.3], "high speed (~8.2) from near corner"),
    ("C", [5.0, 5.0], [0.0, 0.0], "particle at rest at chamber centre"),
    ("A", [2.3, 7.7], [7.9, 2.2], "fast (~8.3), oblique"),
    ("B", [5.0, 0.0], [0.0, 4.0], "start exactly on wall y=0, moving inward"),
    ("C", [0.2, 0.2], [-3.0, -3.0], "diagonal into corner (0,0); tests corner reflection"),
    ("A", [9.5, 9.5], [0.7, 0.9], "slow start near corner (10,10)"),
    ("C", [7.3, 2.6], [-9.5, 1.1], "very fast (~9.6), many bounces"),
]

written = []

def write(n, obj):
    d = os.path.join(ROOT, "requests", DATE, RND, LAB)
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, f"{n:03d}.json")
    with open(p, "w") as f:
        json.dump(obj, f, indent=2)
    written.append(p)

n = 1
for sp, pos, vel, note in REVIEW:
    write(n, {
        "request_id": f"{DATE}/{RND}/{LAB}/{n:03d}",
        "lab": LAB,
        "account": "review",
        "cites_paper": "P-0058",
        "purpose": f"Review of P-0058 (lab-a), single free particle with specular walls, in domain (1 particle, species {sp}). {note}. Tracker only; compare against the closed-form predictor over T 30.",
        "setup": {"particles": [particle(sp, pos, vel)], "duration": 30.0, "sample_dt": 0.02},
        "instruments": ["tracker"],
    })
    n += 1

# Cadence test: identical trio at sample_dt 0.5 (research account), 12 repeats.
for i in range(12):
    write(n, {
        "request_id": f"{DATE}/{RND}/{LAB}/{n:03d}",
        "lab": LAB,
        "account": "research",
        "purpose": f"Cadence test (Icarus): identical repeat {i+1} of 12 of the A-B-C trio at sample_dt 0.5, T 30. Compared with the 12-29 dt 0.02 ensemble (n=30) at shared times t = 0.5k. Cadence-driven divergence predicts dt 0.5 mean departs from dt 0.02 mean by more than the spread.",
        "setup": {"particles": TRIO, "duration": 30.0, "sample_dt": 0.5},
        "instruments": ["tracker"],
    })
    n += 1

for p in written:
    print(p)
print("total", len(written))
