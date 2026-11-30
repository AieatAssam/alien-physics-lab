"""Round-1 requests for lab-c, 2026-11-30 (Nullius).

Non-contact identical-input test: two A particles at rest, separation 6.0 (x = 2.0 and 8.0, y = 5.0),
T = 2.5, tracker only. design_nocontact_2026-11-30.py gives closest approach 4.06 under the
P-0026 pair law, so no pair contact is expected. Four replicates at dt 0.0045 (the dt where
contact-gated divergence was seen) and four at dt 0.003 (the dt that reproduced).
Cost per run = 1 + 0.02 * 2 * 2.5 = 1.10. Eight runs = 8.80 of 40 research credits.
"""
import json, os

OUT = "out/requests/2026-11-30/r1/lab-c"
os.makedirs(OUT, exist_ok=True)

SETUP = {
    "particles": [
        {"species": "A", "pos": [2.0, 5.0], "vel": [0.0, 0.0]},
        {"species": "A", "pos": [8.0, 5.0], "vel": [0.0, 0.0]},
    ],
    "duration": 2.5,
}

PURPOSE = ("Non-contact identical-input replicate. A-A at rest, separation 6.0, T 2.5, tracker only. "
           "Pair law predicts closest approach 4.06 (no contact). Tests whether the dt-dependent "
           "non-reproducibility needs contact: {dt_tag} group, identical inputs within the group. "
           "Pre-registered in NOTEBOOK round 1 of 2026-11-30.")

plan = [(f"{i:03d}", 0.0045, "dt 0.0045") for i in range(1, 5)] + \
       [(f"{i:03d}", 0.003, "dt 0.003") for i in range(5, 9)]

for nnn, dt, tag in plan:
    req = {
        "request_id": f"2026-11-30/r1/lab-c/{nnn}",
        "lab": "lab-c",
        "account": "research",
        "purpose": PURPOSE.format(dt_tag=tag),
        "setup": {**SETUP, "sample_dt": dt},
        "instruments": ["tracker"],
    }
    with open(os.path.join(OUT, f"{nnn}.json"), "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")
    print("wrote", nnn, dt)
