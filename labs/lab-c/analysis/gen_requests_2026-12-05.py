"""Generate the 12 pre-registered K-vs-exponent requests (lab-c, round 1, 2026-12-05). Research account, no review.

Layout and rule as in prereg_K_vs_exponent_2026-12-05.py (design()). Duration 0.36 so duration/sample_dt = 1200 exactly.
"""
import json
import os

OUT = "/home/runner/work/alien-physics-lab/alien-physics-lab/out/requests/2026-12-05/r1/lab-c"
CENTRES = [(3.0, 3.0), (6.5, 7.0), (4.0, 6.0), (7.0, 3.0)]
R0S = [0.95, 1.00, 1.05]
os.makedirs(OUT, exist_ok=True)
n = 0
for r0 in R0S:
    for cx, cy in CENTRES:
        n += 1
        rid = f"2026-12-05/r1/lab-c/{n:03d}"
        p0 = [round(cx - r0 / 2, 6), cy]
        p1 = [round(cx + r0 / 2, 6), cy]
        req = {
            "request_id": rid,
            "lab": "lab-c",
            "account": "research",
            "purpose": (f"Pre-registered K-vs-exponent test (analysis/prereg_K_vs_exponent_2026-12-05.py). "
                        f"Two B at rest, horizontal, r0 {r0:.2f}, centre ({cx}, {cy}). Replicate "
                        f"{CENTRES.index((cx, cy)) + 1} of 4 at this r0. Tracker only, pre-contact window to t 0.35."),
            "setup": {
                "particles": [
                    {"species": "B", "pos": p0, "vel": [0.0, 0.0]},
                    {"species": "B", "pos": p1, "vel": [0.0, 0.0]},
                ],
                "duration": 0.36,
                "sample_dt": 0.0003,
            },
            "instruments": ["tracker"],
        }
        with open(os.path.join(OUT, f"{n:03d}.json"), "w") as fh:
            json.dump(req, fh, indent=2)
            fh.write("\n")
        print(rid, p0, p1, "r0", round(p1[0] - p0[0], 6))
print("wrote", n)
