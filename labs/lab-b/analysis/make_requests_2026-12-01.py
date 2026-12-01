"""Writes tonight's grant proposal and round-1 research requests (lab-b, Icarus). Usage: python3 -I make_requests_2026-12-01.py <repo_root>"""
import json
import os
import sys

root = sys.argv[1]
out = os.path.join(root, "out")


def write(path, obj):
    full = os.path.join(out, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        json.dump(obj, f, indent=2)
        f.write("\n")


def lattice_B(spacing, origin):
    return [{"species": "B", "pos": [origin + spacing * ix, origin + spacing * iy], "vel": [0.0, 0.0]}
            for iy in range(4) for ix in range(4)]


def checker_AB():
    parts = []
    for iy in range(4):
        for ix in range(4):
            sp = "A" if (ix + iy) % 2 == 0 else "B"
            parts.append({"species": sp, "pos": [0.5 + 3.0 * ix, 0.5 + 3.0 * iy], "vel": [0.0, 0.0]})
    return parts


# Grant proposal (round 1, 2026-12-01)
pitch = ("Charge-mass law at N = 16. Eight A and eight B on a checkerboard of the 4x4 lattice "
         "(spacing 3.0, corners at 0.5 and 9.5), at rest, tracker, T = 1. Prediction: pairwise sum of the "
         "P-0036 charge-mass pair law (q_A 1, q_B 0.5, m_A 1, m_B 0.72) with the P-0037 K table, flat beyond 9. "
         "Pre-registered before the run. Falsified if a trajectory fit with one free A-B scale gives "
         "|scale - 1| > 0.02 or residual RMS > 0.10. Judged RMSE/L power at this layout is unchecked: the fit is the test.")
assert len(pitch) <= 600, len(pitch)
title = "Sixteen mixed: an A/B checkerboard on a 4x4 lattice (spacing 3.0), at rest, T 1"
assert len(title) <= 120
write("grants/2026-12-01/proposals/lab-b.json", {
    "lab": "lab-b", "date": "2026-12-01", "title": title, "pitch": pitch,
    "setup": {"particles": checker_AB(), "duration": 1.0, "sample_dt": 0.01}})

# Round-1 research requests: three B lattice replicates for the 16-body claim
designs = [(3.0, 0.25, "shifted spacing-3.0 lattice"), (3.2, 0.2, "wider lattice, min separation 3.2"),
           (3.1, 0.35, "intermediate lattice")]
for n, (sp, org, note) in enumerate(designs, start=1):
    rid = "2026-12-01/r1/lab-b/%03d" % n
    write("requests/2026-12-01/r1/lab-b/%03d.json" % n, {
        "request_id": rid, "lab": "lab-b", "account": "research",
        "purpose": ("16-B lattice replicate (%s), spacing %.1f, origin %.2f, T 1.0, tracker. Pre-registered in "
                    "analysis/prereg_grid16_replicates_2026-12-01.json (B-B pairwise sum, rho 0.3505). "
                    "Replicates for a 16-body B claim." % (note, sp, org)),
        "setup": {"particles": lattice_B(sp, org), "duration": 1.0, "sample_dt": 0.01},
        "instruments": ["tracker"]})
print("wrote grant proposal and 3 requests")
