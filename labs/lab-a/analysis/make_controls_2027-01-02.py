"""Generate research requests 2027-01-02/r1/lab-a/001-008 and check the grant proposal.

Controls: each of the four pairs of the grant proposal, alone in the chamber,
same positions and velocities. Each is filed twice (repeat check).
Run: python3 -I make_controls_2027-01-02.py  (from repo root)
"""
import json
import math
import os

ROOT = "out"
DATE = "2027-01-02"
ROUND = "r1"
LAB = "lab-a"

# Pair centres and species, matching the grant proposal.
PAIRS = [
    ("AA", (2.5, 2.5)),
    ("BC", (7.5, 2.5)),
    ("AB", (2.5, 7.5)),
    ("CC", (7.5, 7.5)),
]
HALF = 0.4   # separation 0.8
SPEED = 0.15  # each particle closes at 0.15


def pair_particles(species, centre):
    cx, cy = centre
    return [
        {"species": species[0], "pos": [cx - HALF, cy], "vel": [SPEED, 0.0]},
        {"species": species[1], "pos": [cx + HALF, cy], "vel": [-SPEED, 0.0]},
    ]


def grant_setup():
    particles = []
    for species, centre in PAIRS:
        particles += pair_particles(species, centre)
    return {"particles": particles, "duration": 10.0, "sample_dt": 0.01}


def check_setup(setup):
    ps = setup["particles"]
    assert 1 <= len(ps) <= 16
    for p in ps:
        assert p["species"] in "ABCDE" and len(p["species"]) == 1
        for v in p["pos"]:
            assert 0.0 <= v <= 10.0
    dmin = min(math.dist(a["pos"], b["pos"])
               for i, a in enumerate(ps) for b in ps[i + 1:])
    assert setup["duration"] / setup["sample_dt"] <= 2000
    return dmin


def main():
    grant = grant_setup()
    dmin = check_setup(grant)
    print("grant min initial separation:", round(dmin, 3))
    # Cross-pair gap (min over pairs of different centres):
    cross = min(
        math.dist(a["pos"], b["pos"])
        for i, (_, c1) in enumerate(PAIRS)
        for (_, c2) in PAIRS[i + 1:]
        for a in pair_particles("AA", c1)
        for b in pair_particles("AA", c2)
    )
    print("nearest cross-pair gap (centre-based, 0.4 offsets):", round(cross, 3))

    req_dir = os.path.join(ROOT, "requests", DATE, ROUND, LAB)
    os.makedirs(req_dir, exist_ok=True)
    n = 0
    for species, centre in PAIRS:
        setup = {
            "particles": pair_particles(species, centre),
            "duration": 10.0,
            "sample_dt": 0.01,
        }
        check_setup(setup)
        cost = 1 + 0.02 * len(setup["particles"]) * setup["duration"]
        for rep in (1, 2):
            n += 1
            rid = f"{DATE}/{ROUND}/{LAB}/{n:03d}"
            req = {
                "request_id": rid,
                "lab": LAB,
                "account": "research",
                "purpose": (
                    f"Control for grant proposal {DATE}: pair {species} alone "
                    f"(separation 0.8, closing at 0.15 each, as round-2 probes 007-012), "
                    f"same positions as its block in the 8-particle grant run. "
                    f"Repeat {rep} of 2. Tests whether the sub-1 collision-window misfit is pair-level."
                ),
                "setup": setup,
                "instruments": ["tracker"],
            }
            path = os.path.join(req_dir, f"{n:03d}.json")
            with open(path, "w") as f:
                json.dump(req, f, indent=2)
                f.write("\n")
            print(path, species, "cost", round(cost, 2))
    print("requests filed:", n)


if __name__ == "__main__":
    main()
