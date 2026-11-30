"""Writes the eight review requests for P-0038 (lab-vernier, round 3, 2026-11-30). Stdlib only.

Usage: python3 -I file_review_P0038_2026-11-30.py <repo_root>
Writes out/requests/2026-11-30/r3/lab-vernier/001..008.json. Each setup is run through the paper's predict()
first; a refusal aborts the write.
"""
import importlib.util
import json
import math
import os
import sys

REPO = sys.argv[1]
OUT = os.path.join(REPO, "out", "requests", "2026-11-30", "r3", "lab-vernier")
spec = importlib.util.spec_from_file_location("pm_P0038", f"{REPO}/papers/P-0038/model.py")
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)

LAB = "lab-vernier"
DATE_ROUND = "2026-11-30/r3/lab-vernier"
PURPOSE = ("Review of P-0038 (lab-b, B-B pair at rest, pre-contact). Two species-B particles at rest, "
           "tracker only, in domain (N = 2, d0 in [2.5, 9.0]). {} Pre-registered: "
           "out/labs/lab-vernier/analysis/prereg_review_P0038_2026-11-30.md.")


def pair(p0, p1):
    return [{"species": "B", "pos": list(p0), "vel": [0.0, 0.0]},
            {"species": "B", "pos": list(p1), "vel": [0.0, 0.0]}]


def horiz(d, cx=5.0, cy=5.0):
    return (cx - d / 2, cy), (cx + d / 2, cy)


def vert(d, cx=5.0, cy=5.0):
    return (cx, cy - d / 2), (cx, cy + d / 2)


def diag(d, cx, cy, ang_deg=30.0):
    u = math.cos(math.radians(ang_deg)), math.sin(math.radians(ang_deg))
    h = d / 2
    return (cx - h * u[0], cy - h * u[1]), (cx + h * u[0], cy + h * u[1])


SPEC = [
    ("001", horiz(9.0), 12.0, 0.006, "Far edge, d0 9.0 exactly, horizontal, T 12 (longest pre-contact run in the domain)."),
    ("002", diag(8.5, 5.5, 5.5), 12.0, 0.006, "Far edge region, d0 8.5 at 30 deg, off-centre; orientation and position check."),
    ("003", diag(6.0, 5.5, 4.5), 6.0, 0.003, "Mid range, d0 6.0 at 30 deg, off-centre, T 6 (approach to about 2.8)."),
    ("004", horiz(4.0), 2.0, 0.001, "Mid-close, d0 4.0 horizontal, T 2."),
    ("005", horiz(2.5), 0.6, 0.001, "Lower edge, d0 2.5 exactly (exact binary positions 3.75, 6.25), T 0.6 (min separation about 2.28)."),
    ("006", vert(3.0), 1.0, 0.001, "d0 3.0 vertical (node radius), T 1.0 (min separation about 2.57)."),
    ("007", horiz(7.5), 6.0, 0.003, "d0 7.5 horizontal, T 6 (min separation about 6.2)."),
    ("008", vert(2.6), 0.8, 0.001, "Lower edge, d0 2.6 vertical, T 0.8 (min separation about 2.09, pre-contact)."),
]

os.makedirs(OUT, exist_ok=True)
for num, (p0, p1), T, dt, note in SPEC:
    setup = {"particles": pair(p0, p1), "duration": T, "sample_dt": dt}
    assert abs(round(dt / 0.001) * 0.001 - dt) < 1e-9, "sample_dt must be a multiple of 0.001"
    assert T / dt <= 2000 + 1e-9, "more than 2000 samples"
    d0 = math.dist(p0, p1)
    assert 2.5 - 1e-12 <= d0 <= 9.0 + 1e-12, (num, d0)
    M.predict(setup)  # raises if the paper refuses
    cost = 1 + 0.02 * 2 * T
    req = {
        "request_id": f"2026-11-30/r3/lab-vernier/{num}",
        "lab": LAB,
        "account": "review",
        "purpose": PURPOSE.format(note),
        "cites_paper": "P-0038",
        "setup": {"particles": setup["particles"], "duration": T, "sample_dt": dt},
        "instruments": ["tracker"],
    }
    with open(os.path.join(OUT, f"{num}.json"), "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")
    print(num, f"d0={d0:.4f} T={T} dt={dt} cost={cost:.3f} predict ok")
