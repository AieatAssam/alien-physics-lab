"""Round 2 (2027-01-02) research requests: at-rest pair force map below separation 1.

Each request is one isolated pair, both particles at rest, separation 0.6, T 2.0.
At rest the early displacement x(t) = x0 + 0.5 a t^2 is set by the radial force at
r = 0.6 alone, so the t <= 2 residual against P-0059 is a direct test of the force
magnitude at short range (no closing speed, no crowd).

Pre-registration (written before results):
  P-0059 model (R_FLOOR 0.5) predicts t <= 2 RMSE/L <= 0.012 per pair if the radial
  law holds at r = 0.6. Falsified if >= 0.02 for a pair type with two repeats agreeing.

Run from the repo root: python3 -I out/labs/lab-a/analysis/make_rest_map_2027-01-02.py
"""
import json
import math
import os

ROOT = "out"
DATE = "2027-01-02"
ROUND = "r2"
LAB = "lab-a"
SEP = 0.6
CENTRE = (5.0, 5.0)
DURATION = 2.0
SAMPLE_DT = 0.01

# (label, species pair). AA and AC get a repeat; the rest are single runs.
PLAN = [
    ("AA", "AA", 1), ("AA", "AA", 2),
    ("BB", "BB", 1),
    ("CC", "CC", 1),
    ("AB", "AB", 1), ("AB", "AB", 2),
    ("BC", "BC", 1),
    ("AC", "AC", 1), ("AC", "AC", 2),
]


def pair(species):
    cx, cy = CENTRE
    return [
        {"species": species[0], "pos": [cx - SEP / 2, cy], "vel": [0.0, 0.0]},
        {"species": species[1], "pos": [cx + SEP / 2, cy], "vel": [0.0, 0.0]},
    ]


def main():
    req_dir = os.path.join(ROOT, "requests", DATE, ROUND, LAB)
    os.makedirs(req_dir, exist_ok=True)
    for i, (label, species, rep) in enumerate(PLAN, start=1):
        setup = {"particles": pair(species), "duration": DURATION, "sample_dt": SAMPLE_DT}
        cost = 1 + 0.02 * len(setup["particles"]) * DURATION
        rid = f"{DATE}/{ROUND}/{LAB}/{i:03d}"
        req = {
            "request_id": rid,
            "lab": LAB,
            "account": "research",
            "purpose": (f"At-rest pair {label} at separation {SEP}, T {DURATION}, repeat {rep}. "
                        "Direct test of the radial force at r 0.6 (below 1), no closing speed, no crowd. "
                        "Pre-registered: P-0059 t<=2 RMSE/L <= 0.012 holds, >= 0.02 falsifies."),
            "setup": setup,
            "instruments": ["tracker"],
        }
        path = os.path.join(req_dir, f"{i:03d}.json")
        with open(path, "w") as f:
            json.dump(req, f, indent=2)
            f.write("\n")
        print(rid, label, "rep", rep, "cost", cost)
    print("total cost", round(len(PLAN) * (1 + 0.02 * 2 * DURATION), 2))


if __name__ == "__main__":
    main()
