"""Generates the 2026-11-29 round-3 requests for lab-a (Plumbline) and validates them against the schema.

001  grant    the proposal's own 16-body grid (grants/2026-11-29/proposals/lab-a.json), T = 2, tracker
002  research replicate of 001 (same setup, research account)
003  research C-C fall from separation 9, DIAGONAL (replicate of 2026-11-27/r3/005, horizontal)
004  research B-B fall from separation 9, DIAGONAL (replicate of 2026-11-27/r3/004, horizontal)
005  research all-A 4x4 grid, spacing 2.5, T = 2 (same geometry as 001, no B/C couplings)

Note: 2026-11-27/r3/002 and r3/003 were labelled "fall from 9, diagonal" but sit at separation 18.0
(endpoints (-1.364, -1.364) and (11.364, 11.364)). They are not used. Diagonal falls here are built at
separation exactly 9.0 about the centre (5, 5).

Run: python3 -I make_2026-11-29_r3_requests.py <repo_root> <site-packages dir for jsonschema>
"""
import json
import math
import os
import sys

sys.path.insert(0, sys.argv[2])
import jsonschema  # noqa: E402

ROOT = sys.argv[1]
DATE = "2026-11-29"
ROUND = "r3"
LAB = "lab-a"
OUT = os.path.join(ROOT, "out", "requests", DATE, ROUND, LAB)

grant_setup = json.load(open(os.path.join(ROOT, "grants", DATE, "proposals", "lab-a.json")))["setup"]

half = 4.5 / math.sqrt(2.0)  # separation 9.0 along the diagonal, centred at (5, 5)
diag_a = [5.0 - half, 5.0 - half]
diag_b = [5.0 + half, 5.0 + half]
assert abs(math.dist(diag_a, diag_b) - 9.0) < 1e-9


def pair(species_a, species_b):
    return {
        "duration": 10.0,
        "sample_dt": 0.005,
        "particles": [
            {"species": species_a, "pos": diag_a, "vel": [0.0, 0.0]},
            {"species": species_b, "pos": diag_b, "vel": [0.0, 0.0]},
        ],
    }


requests = [
    ("001", "grant",
     "Grant main event (Plumbline, 2026-11-29): 16 bodies, mixed A/B/C on a 4x4 grid of spacing 2.5, at rest, T = 2. "
     "Tests whether the close-range force stays bounded. Singular charge-mass law predicts close approaches to a few "
     "hundredths around t 1.3 to 1.5 (not step-converged: 0.038, 0.029, 0.024 at dt 0.002, 0.001, 0.0005).",
     grant_setup),
    ("002", "research",
     "Replicate of 001 (same setup, research account). Tests repeatability of the grant run against tracker noise.",
     grant_setup),
    ("003", "research",
     "Long C-C fall from separation 9, DIAGONAL: replicate of 2026-11-27/r3/005 (horizontal). Factorisation "
     "(q_C^2 = 0.25) predicts g_CC = 0.25; the horizontal fit gave 0.28.",
     pair("C", "C")),
    ("004", "research",
     "Long B-B fall from separation 9, DIAGONAL: replicate of 2026-11-27/r3/004 (horizontal). Factorisation "
     "(q_B^2 = 0.25) predicts g_BB = 0.25; the horizontal fit gave 0.26.",
     pair("B", "B")),
    ("005", "research",
     "Same 4x4 grid as 001 (spacing 2.5, at rest, T = 2), all 16 bodies species A. Removes the uncertain "
     "B/C couplings so the close-range test uses only the A-A law (K table, measured to 2 to 3 per cent).",
     {
         "duration": 2.0,
         "sample_dt": 0.005,
         "particles": [
             {"species": "A", "pos": [1.25 + 2.5 * i, 1.25 + 2.5 * j], "vel": [0.0, 0.0]}
             for j in range(4) for i in range(4)
         ],
     }),
]

schema = json.load(open(os.path.join(ROOT, "protocol", "request.schema.json")))
os.makedirs(OUT, exist_ok=True)
for num, account, purpose, setup in requests:
    doc = {
        "request_id": "%s/%s/%s/%s" % (DATE, ROUND, LAB, num),
        "lab": LAB,
        "account": account,
        "purpose": purpose,
        "setup": setup,
        "instruments": ["tracker"],
    }
    jsonschema.validate(doc, schema)
    cost = 1 + 0.02 * len(setup["particles"]) * setup["duration"]
    path = os.path.join(OUT, num + ".json")
    with open(path, "w") as f:
        json.dump(doc, f, indent=2)
        f.write("\n")
    print("%s %s account=%s N=%d T=%.2f dt=%.4f est.cost=%.2f" % (
        path, doc["request_id"], account, len(setup["particles"]), setup["duration"], setup["sample_dt"], cost))
