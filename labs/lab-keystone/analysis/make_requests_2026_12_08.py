"""Writes tonight's round-3 requests for lab-keystone (run with python3 -I from the repo root).
Grant: lattice-8 at spacing 1.0 (001 base T10, 002 permuted T10, 003 base T30).
Research: close-range pair checks and one moving four-particle run.
"""
import json, os

DATE = "2026-12-08"
ROUND = "r3"
LAB = "lab-keystone"
OUT = os.path.join("out", "requests", DATE, ROUND, LAB)


def lattice(variant):
    if variant == "permuted":
        row1 = ["C", "A", "B", "C"]; row2 = ["A", "B", "C", "A"]
    else:
        row1 = ["A", "B", "C", "A"]; row2 = ["B", "C", "A", "B"]
    parts = []
    for k, s in enumerate(row1):
        parts.append({"species": s, "pos": [4.0 + k, 4.5], "vel": [0.0, 0.0]})
    for k, s in enumerate(row2):
        parts.append({"species": s, "pos": [4.0 + k, 5.5], "vel": [0.0, 0.0]})
    return parts


REQS = [
    ("grant", "Grant (lab-keystone, 2026-12-08): mixed A/B/C lattice of eight at spacing 1.0, at rest, T 10 (base layout). Pre-registered in out/labs/lab-keystone/analysis/prereg_grant_lattice8_r1_2026_12_08.py: Model A (P-0044 table) and Model B (r=1 close-range coefficients), pass RMSE/L <= 0.01 for t <= 0.5.",
     {"particles": lattice("base"), "duration": 10.0, "sample_dt": 0.01}),
    ("grant", "Grant (lab-keystone, 2026-12-08): same lattice with species permuted (C A B C / A B C A), T 10. Tests whether the species assignment changes the close-range collapse, against the same two pre-registered models.",
     {"particles": lattice("permuted"), "duration": 10.0, "sample_dt": 0.01}),
    ("grant", "Grant (lab-keystone, 2026-12-08): base lattice of eight at spacing 1.0, extended to T 30 (2000 samples). Tests long-time behaviour after the initial collapse; exam-length duration for a close-range crowd.",
     {"particles": lattice("base"), "duration": 30.0, "sample_dt": 0.015}),
    ("research", "Research (lab-keystone): A-C pair at rest, separation 1.0 horizontal, centred at (5,5), T 10. Repulsive (K_AC -6.25, K_CA -14.78 at r=1). Tests whether the r=1 repulsion carries over into separations 2 to 5 with constant K/r^2.5.",
     {"particles": [{"species": "A", "pos": [4.5, 5.0], "vel": [0.0, 0.0]}, {"species": "C", "pos": [5.5, 5.0], "vel": [0.0, 0.0]}], "duration": 10.0, "sample_dt": 0.02}),
    ("research", "Research (lab-keystone): C-C pair at rest, separation 1.0 horizontal, centred at (5,5), T 10. Attractive (K_CC 9.31 at r=1). Probes post-contact motion and whether the pair collapses to the contact floor.",
     {"particles": [{"species": "C", "pos": [4.5, 5.0], "vel": [0.0, 0.0]}, {"species": "C", "pos": [5.5, 5.0], "vel": [0.0, 0.0]}], "duration": 10.0, "sample_dt": 0.02}),
    ("research", "Research (lab-keystone): B-B pair at rest, separation 1.0 vertical, centred at (5,5), T 10. Attractive (K_BB about 3.9 at r=1). Orientation check against the horizontal P-0017 and P-0019 runs.",
     {"particles": [{"species": "B", "pos": [5.0, 4.5], "vel": [0.0, 0.0]}, {"species": "B", "pos": [5.0, 5.5], "vel": [0.0, 0.0]}], "duration": 10.0, "sample_dt": 0.02}),
    ("research", "Research (lab-keystone): four moving particles, species A B C A, initial separations 0.9 to 1.6, velocities 0.2 to 0.3, T 15 (500 samples). Exam-like moving crowd at close range, to see whether the pair constants hold when particles move.",
     {"particles": [{"species": "A", "pos": [3.0, 3.0], "vel": [0.3, 0.1]}, {"species": "B", "pos": [4.2, 3.0], "vel": [0.0, 0.3]}, {"species": "C", "pos": [3.6, 4.1], "vel": [-0.2, -0.1]}, {"species": "A", "pos": [4.6, 4.3], "vel": [0.2, -0.2]}], "duration": 15.0, "sample_dt": 0.03}),
]


def main():
    os.makedirs(OUT, exist_ok=True)
    for n, (acct, purpose, setup) in enumerate(REQS, start=1):
        rid = f"{DATE}/{ROUND}/{LAB}/{n:03d}"
        req = {"request_id": rid, "lab": LAB, "account": acct, "purpose": purpose, "setup": setup,
               "instruments": ["tracker"]}
        path = os.path.join(OUT, f"{n:03d}.json")
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(req, fh, indent=2)
            fh.write("\n")
        k = 0.02
        N = len(setup["particles"]); T = setup["duration"]
        print(rid, acct, "N", N, "T", T, "samples", int(round(T / setup["sample_dt"])), "cost~", round(1 + k * N * T, 2))


if __name__ == "__main__":
    main()
