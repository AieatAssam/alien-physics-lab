"""Write round-1 (2026-12-15) research requests for lab-b. Usage: python3 -I make_requests_2026-12-15.py <repo_root>"""
import json, os, sys
root = sys.argv[1]
d = os.path.join(root, "out/requests/2026-12-15/r1/lab-b")
os.makedirs(d, exist_ok=True)
def pair(sp1, sp2, off, spd):
    return [
        {"species": sp1, "pos": [2.0, 5.0], "vel": [spd, 0.0]},
        {"species": sp2, "pos": [5.0, 5.0 + off], "vel": [-spd, 0.0]},
    ]
crowd = [
    {"species": "A", "pos": [3.0, 3.5], "vel": [0.5, 0.0]},
    {"species": "B", "pos": [4.5, 3.5], "vel": [-0.5, 0.0]},
    {"species": "C", "pos": [6.0, 3.5], "vel": [0.5, 0.0]},
    {"species": "A", "pos": [7.5, 3.5], "vel": [-0.5, 0.0]},
    {"species": "B", "pos": [3.0, 5.0], "vel": [0.0, 0.5]},
    {"species": "C", "pos": [4.5, 5.0], "vel": [0.0, -0.5]},
    {"species": "A", "pos": [6.0, 5.0], "vel": [0.0, 0.5]},
    {"species": "B", "pos": [7.5, 5.0], "vel": [0.0, -0.5]},
]
reqs = [
    ("001", "C-C graze, offset 2.0, speed 1.0, T3: species test of the core exponent (same geometry as r3/002 A-B).",
     {"particles": pair("C", "C", 2.0, 1.0), "duration": 3.0, "sample_dt": 0.01}),
    ("002", "A-A graze, offset 2.0, speed 1.0, T3: deep approach (min sep ~0.4) to probe the core exponent.",
     {"particles": pair("A", "A", 2.0, 1.0), "duration": 3.0, "sample_dt": 0.01}),
    ("003", "A-B graze, offset 1.5, speed 1.0, T3: deep approach (min sep ~0.35), mixed species.",
     {"particles": pair("A", "B", 1.5, 1.0), "duration": 3.0, "sample_dt": 0.01}),
    ("004", "Eight mixed moving particles, two rows, spacing 1.5, speed 0.5, T10: exam-shaped crowd test of the pair sum.",
     {"particles": crowd, "duration": 10.0, "sample_dt": 0.01}),
    ("005", "Same eight-particle crowd, T30: long-duration test of the pair sum (exam length).",
     {"particles": crowd, "duration": 30.0, "sample_dt": 0.02}),
]
for nnn, purpose, setup in reqs:
    req = {
        "request_id": "2026-12-15/r1/lab-b/" + nnn,
        "lab": "lab-b",
        "account": "research",
        "purpose": purpose,
        "setup": setup,
        "instruments": ["tracker"],
    }
    with open(os.path.join(d, nnn + ".json"), "w") as f:
        json.dump(req, f, indent=2)
    cost = 1 + 0.02 * len(setup["particles"]) * setup["duration"]
    print(nnn, "cost≈%.2f" % cost, purpose[:60])
