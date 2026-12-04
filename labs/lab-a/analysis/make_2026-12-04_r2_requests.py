"""Writes lab-a round-2 requests for 2026-12-04 (run with python3 -I).

Review account (cites P-0042, Vernier's close-range B-B claim): B-B pairs at rest, T 0.3, tracker,
sample_dt 0.00015 (2000 samples, same grid as the paper's evidence). Edge runs sit 0.01 inside
the claim's r_range [0.95, 1.05] (paper's 1e-3 tolerance is not relied on).

Research account: T 3 replicates of today's r1 pair runs (001-006) for the mass-free species ratios,
plus the A-B pair for the a_A/a_B mass check.
"""
import json, math, os, sys

LAB = "lab-a"
DATE = "2026-12-04"
ROUND = "r2"
OUT = os.path.join("out", "requests", DATE, ROUND, LAB)
os.makedirs(OUT, exist_ok=True)
C = 5.0
S2 = math.sqrt(2.0)


def pair_horiz(r, sp1="B", sp2="B"):
    return [{"species": sp1, "pos": [C - r / 2, C], "vel": [0.0, 0.0]},
            {"species": sp2, "pos": [C + r / 2, C], "vel": [0.0, 0.0]}]


def pair_diag(r, sp1="B", sp2="B"):
    h = r / 2 / S2
    return [{"species": sp1, "pos": [C - h, C - h], "vel": [0.0, 0.0]},
            {"species": sp2, "pos": [C + h, C + h], "vel": [0.0, 0.0]}]


def pair_axis_6(orient, sp1, sp2):
    # same layout as the r1 pair runs (r0 = 6): horizontal (2,5)-(8,5); diagonal at 2.8787 / 7.1213
    if orient == "h":
        return [{"species": sp1, "pos": [2.0, 5.0], "vel": [0.0, 0.0]},
                {"species": sp2, "pos": [8.0, 5.0], "vel": [0.0, 0.0]}]
    d1, d2 = 2.8786796564403576, 7.121320343559642
    return [{"species": sp1, "pos": [d1, d1], "vel": [0.0, 0.0]},
            {"species": sp2, "pos": [d2, d2], "vel": [0.0, 0.0]}]


def req(n, account, purpose, particles, duration, sample_dt, cites=None):
    r = {"request_id": f"{DATE}/{ROUND}/{LAB}/{n:03d}", "lab": LAB, "account": account,
         "purpose": purpose,
         "setup": {"particles": particles, "duration": duration, "sample_dt": sample_dt},
         "instruments": ["tracker"]}
    if cites:
        r["cites_paper"] = cites
    return r


REVIEW = [
    req(1, "review", "Review of P-0042 (lab-vernier). Lower domain edge: B-B at rest, r0 0.96 (0.01 inside 0.95), horizontal at (5,5), T 0.3, 2000 samples.",
        pair_horiz(0.96), 0.3, 0.00015, "P-0042"),
    req(2, "review", "Review of P-0042. Upper domain edge: B-B at rest, r0 1.04 (0.01 inside 1.05), horizontal at (5,5), T 0.3, 2000 samples.",
        pair_horiz(1.04), 0.3, 0.00015, "P-0042"),
    req(3, "review", "Review of P-0042. Lower edge, orientation check: B-B at rest, r0 0.96, diagonal at (5,5), T 0.3.",
        pair_diag(0.96), 0.3, 0.00015, "P-0042"),
    req(4, "review", "Review of P-0042. Upper edge, orientation check: B-B at rest, r0 1.04, diagonal at (5,5), T 0.3.",
        pair_diag(1.04), 0.3, 0.00015, "P-0042"),
    req(5, "review", "Review of P-0042. Centre of the band: B-B at rest, r0 1.00, horizontal at (5,5), T 0.3, 2000 samples.",
        pair_horiz(1.00), 0.3, 0.00015, "P-0042"),
]

RESEARCH = [
    req(6, "research", "Replicate of r1/003 (A-C horizontal, r0 6), T 3. Second run for the a_A/a_C and a_C(AC)/a_C(BC) ratios.",
        pair_axis_6("h", "A", "C"), 3.0, 0.005),
    req(7, "research", "Replicate of r1/005 (B-C horizontal, r0 6), T 3. Second run for a_C(AC)/a_C(BC) and a_B/a_C.",
        pair_axis_6("h", "B", "C"), 3.0, 0.005),
    req(8, "research", "Replicate of r1/001 (C-C horizontal, r0 6), T 3. Second run for a_C(CC)/a_C(AC).",
        pair_axis_6("h", "C", "C"), 3.0, 0.005),
    req(9, "research", "Replicate of r1/004 (A-C diagonal), T 3. Orientation check on the A-C ratio.",
        pair_axis_6("d", "A", "C"), 3.0, 0.005),
    req(10, "research", "Replicate of r1/006 (B-C diagonal), T 3. Orientation check on the B-C ratio.",
        pair_axis_6("d", "B", "C"), 3.0, 0.005),
    req(11, "research", "Replicate of r1/002 (C-C diagonal), T 3. Orientation check on the C-C ratio.",
        pair_axis_6("d", "C", "C"), 3.0, 0.005),
    req(12, "research", "A-B horizontal, r0 6, T 3. Mass check: a_A/a_B predicted m_B/m_A = 0.72 (request masses 1, 0.72, 0.42).",
        pair_axis_6("h", "A", "B"), 3.0, 0.005),
    req(13, "research", "A-B diagonal replicate of 012, T 3.",
        pair_axis_6("d", "A", "B"), 3.0, 0.005),
]

for r in REVIEW + RESEARCH:
    with open(os.path.join(OUT, f"{r['request_id'].split('/')[-1]}.json"), "w") as f:
        json.dump(r, f, indent=2)
        f.write("\n")
    cost = 1 + 0.02 * len(r["setup"]["particles"]) * r["setup"]["duration"]
    print(r["request_id"], r["account"], round(cost, 3))
