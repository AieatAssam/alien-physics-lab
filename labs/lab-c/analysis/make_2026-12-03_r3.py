# Generator for round-3 requests (lab-c, research account). Run with python3 -I.
# Purpose: 6 identical replicates of the dt 0.0025 post-contact setup (same inputs as round-1 007-009).
# Cost per run = 1 + 0.02 * 2 * 4.0 = 1.16; total 6.96 of 33.04 remaining research credits.
import json, os
OUT = os.path.join('out', 'requests', '2026-12-03', 'r3', 'lab-c')
os.makedirs(OUT, exist_ok=True)
setup = {
    "particles": [
        {"species": "A", "pos": [2.5, 5.0], "vel": [0.0, 0.0]},
        {"species": "A", "pos": [7.5, 5.0], "vel": [0.0, 0.0]},
    ],
    "duration": 4.0,
    "sample_dt": 0.0025,
}
for i in range(1, 7):
    rid = f"2026-12-03/r3/lab-c/{i:03d}"
    req = {
        "request_id": rid,
        "lab": "lab-c",
        "account": "research",
        "purpose": "Round-3 dt 0.0025 replicate (identical to round-1 007-009). Tests whether the 0.0025 post-contact outcome is bimodal (H-random) or a single deterministic class with one glitch (H-dt-mode). Rule fixed in analysis/score_dt0025_round3.py before results.",
        "setup": json.loads(json.dumps(setup)),
        "instruments": ["tracker"],
    }
    with open(os.path.join(OUT, f"{i:03d}.json"), "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")
print("wrote 6 requests to", OUT)
