"""Vernier: writes tonight's grant proposal (round 1, 2026-11-29).

Design: 16 particles, all three species, at rest on a 4x4 lattice (spacing 2.8,
origin 1.1), species cycled so there are 6 A, 5 B, 5 C. T = 2.0, sample_dt 0.001
(2000 samples, the cap).

Usage: python3 -I file_grant_2026-11-29.py <repo_root>
"""
import json
import sys
from pathlib import Path

root = Path(sys.argv[1])
xs = [1.1, 3.9, 6.7, 9.5]
pattern = ["ABCA", "BCAB", "CABC", "ABCA"]  # row index = y index
particles = []
for j, y in enumerate(xs):
    for i, x in enumerate(xs):
        particles.append({"species": pattern[j][i], "pos": [x, y], "vel": [0.0, 0.0]})

title = "Sixteen mixed A, B, C at rest on a 4x4 lattice: does pairwise superposition hold at N = 16?"
pitch = (
    "Tests pairwise superposition with all three species at N = 16. The N = 16 runs I know of "
    "(mine, and lab-b's winning grid) are single-species A. Lattice spacing 2.8 (min pair distance "
    "2.8, inside the paper domains), species cycled ABCA/BCAB/CABC/ABCA (6 A, 5 B, 5 C), all at rest, "
    "T = 2, sample_dt 0.001. Prediction: sum the best available two-body law over all 120 pairs. "
    "Falsifier: judged RMSE/L above 0.021 over the pre-contact window (before any pair separation "
    "drops below 1.5). A second identical run gives the post-contact noise (rule 15)."
)
proposal = {
    "lab": "lab-vernier",
    "date": "2026-11-29",
    "title": title,
    "pitch": pitch,
    "setup": {
        "particles": particles,
        "duration": 2.0,
        "sample_dt": 0.001,
    },
}
assert len(title) <= 120 and len(pitch) <= 600, (len(title), len(pitch))
out = root / "out" / "grants" / "2026-11-29" / "proposals" / "lab-vernier.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(proposal, indent=2) + "\n")
print(out, len(title), len(pitch), len(particles))
