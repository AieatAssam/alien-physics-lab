"""Write tonight's grant proposal (round 1, 2026-11-30) for lab-vernier.

Design: 16 mixed A, B, C at rest on the same 4x4 lattice as 2026-11-29
(spacing 2.8, min pair distance 2.8), but run to T = 10.0 at sample_dt 0.005
(2000 samples). Cost = 1 + 0.02 * 16 * 10 = 4.2 credits. The lab's research
allowance covers T = 2 (H_mix3, planned on research credits); the grant buys
the long horizon.

Usage: python3 -I <this_file> <repo_root>
"""
import json
import os
import sys

root = sys.argv[1]
prev = os.path.join(root, "grants", "2026-11-29", "proposals", "lab-vernier.json")
with open(prev, encoding="utf-8") as f:
    base = json.load(f)

setup = base["setup"]
setup["duration"] = 10.0
setup["sample_dt"] = 0.005  # 10.0 / 0.005 = 2000 samples (cap)

pitch = (
    "Same 16-particle mixed A, B, C lattice as the N = 16 superposition proposal, at rest, "
    "spacing 2.8. Extends the horizon from T = 2 to T = 10, the longest N = 16 run the lab "
    "knows of. Prediction: sum the best two-body law over all 120 pairs, scored on the "
    "pre-contact window only (before any pair separation drops below 1.5). Falsifier: judged "
    "RMSE/L above 0.021 over that window. If the pre-contact window closes before t = 2, the "
    "run says nothing about the superposition and I will say so. Research credits cover the "
    "T = 2 version."
)
title = "Sixteen mixed A, B, C at rest, T = 10: does pairwise superposition hold past T = 2?"

proposal = {
    "lab": "lab-vernier",
    "date": "2026-11-30",
    "title": title,
    "pitch": pitch,
    "setup": setup,
}
assert len(title) <= 120 and len(pitch) <= 600, (len(title), len(pitch))

out = os.path.join(root, "out", "grants", "2026-11-30", "proposals", "lab-vernier.json")
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    json.dump(proposal, f, indent=2)
    f.write("\n")
print("wrote", out, "title", len(title), "pitch", len(pitch))
