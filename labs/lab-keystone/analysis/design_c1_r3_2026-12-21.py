"""Design round-3 clean c1 checks for P-0052 (lab-keystone, 2026-12-21).

Usage: python3 -B -I design_c1_r3_2026-12-21.py <repo_root>
Candidates are inside P-0052's domain (species A,B,C; 1 to 4 particles; all initial pair seps in [5,9]).
For each, prints predicted min pair separation from P-0052 predict() (not a fit). Only candidates whose
predicted min sep is >= 3.0 are kept, so that the measured run is likely clean (>= 2.5) and c1 is testable.
Budget: research 4.2 credits left today. cost = 1 + 0.02 * N * T.
"""
import importlib.util
import math
import os
import sys

root = sys.argv[1]
spec = importlib.util.spec_from_file_location("p0052", os.path.join(root, "papers/P-0052/model.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def min_sep(setup):
    pred = m.predict(setup)
    best = float("inf")
    for s in pred:
        ps = s["particles"]
        for a in range(len(ps)):
            for b in range(a + 1, len(ps)):
                best = min(best, math.dist(ps[a]["pos"], ps[b]["pos"]))
    return round(best, 3), pred[-1]["particles"]


cands = {
    "N4_ABCB_square6_T5": {
        "particles": [{"species": "A", "pos": [2.0, 2.0], "vel": [0.1, 0.0]},
                      {"species": "B", "pos": [8.0, 2.0], "vel": [0.0, 0.1]},
                      {"species": "C", "pos": [8.0, 8.0], "vel": [-0.1, 0.0]},
                      {"species": "B", "pos": [2.0, 8.0], "vel": [0.0, -0.1]}],
        "duration": 5.0, "sample_dt": 0.05},
    "N2_AC_sep6_T10": {
        "particles": [{"species": "A", "pos": [2.0, 5.0], "vel": [0.0, 0.2]},
                      {"species": "C", "pos": [8.0, 5.0], "vel": [0.0, -0.2]}],
        "duration": 10.0, "sample_dt": 0.05},
    "N2_BC_sep6_T9": {
        "particles": [{"species": "B", "pos": [5.0, 2.0], "vel": [0.0, 0.3]},
                      {"species": "C", "pos": [5.0, 8.0], "vel": [0.0, -0.3]}],
        "duration": 9.0, "sample_dt": 0.05},
}
for name, setup in cands.items():
    ms, last = min_sep(setup)
    cost = 1 + 0.02 * len(setup["particles"]) * setup["duration"]
    print(f"{name}: predicted min pair sep {ms}, cost {round(cost, 3)}, keep={ms >= 3.0}")
    print("   predicted final positions:", [p["pos"] for p in last])
