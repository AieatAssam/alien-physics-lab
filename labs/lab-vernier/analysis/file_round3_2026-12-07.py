"""Files round-3 (2026-12-07) requests 001-008: close-range AB and CC pair coefficients at separations 0.5 and 0.6.

Two particles at rest, tracker only, duration 0.3, sample_dt 0.00015 (2000 samples). Two replicate placements per
design to check translation invariance. Research account. Cost per run = 1 + 0.02*2*0.3 = 1.012.
Usage: python3 -I file_round3_2026-12-07.py
"""
import json, os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
OUT = os.path.join(ROOT, "out/requests/2026-12-07/r3/lab-vernier")
os.makedirs(OUT, exist_ok=True)

DESIGNS = [
    ("AB", 0.5, [4.75, 5.0], [5.25, 5.0]),
    ("AB", 0.5, [3.75, 3.0], [4.25, 3.0]),
    ("AB", 0.6, [4.7, 5.0], [5.3, 5.0]),
    ("AB", 0.6, [3.7, 3.0], [4.3, 3.0]),
    ("CC", 0.5, [4.75, 5.0], [5.25, 5.0]),
    ("CC", 0.5, [3.75, 3.0], [4.25, 3.0]),
    ("CC", 0.6, [4.7, 5.0], [5.3, 5.0]),
    ("CC", 0.6, [3.7, 3.0], [4.3, 3.0]),
]

for i, (pair, r0, p1, p2) in enumerate(DESIGNS, start=1):
    sp1, sp2 = pair[0], pair[1]
    req = {
        "request_id": f"2026-12-07/r3/lab-vernier/{i:03d}",
        "lab": "lab-vernier",
        "account": "research",
        "purpose": (f"Round 3 close-range pair {pair} at rest, initial separation {r0}, duration 0.3, tracker only. "
                    "Settles the open AB and CC close-range coefficients (notebook item 2): round-1 AB gave 2.87 at 0.5 "
                    "and 3.35 at 0.6, batch A gave 4.00 at 0.6. Replicate placement checks translation invariance."),
        "setup": {
            "particles": [
                {"species": sp1, "pos": p1, "vel": [0.0, 0.0]},
                {"species": sp2, "pos": p2, "vel": [0.0, 0.0]},
            ],
            "duration": 0.3,
            "sample_dt": 0.00015,
        },
        "instruments": ["tracker"],
    }
    with open(os.path.join(OUT, f"{i:03d}.json"), "w") as f:
        json.dump(req, f, indent=2)
    print("wrote", i, pair, r0)
