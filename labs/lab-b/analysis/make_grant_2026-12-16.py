"""Write tonight's grant proposal (ring of 8 mixed particles, T30). Usage: python3 -I make_grant_2026-12-16.py <out_path>"""
import json, math, sys
ring = [(1.5, 1.5), (5.0, 1.5), (8.5, 1.5), (8.5, 5.0), (8.5, 8.5), (5.0, 8.5), (1.5, 8.5), (1.5, 5.0)]
species = ["A", "B", "C", "A", "B", "C", "A", "B"]
speed = 0.3
parts = []
for s, (x, y) in zip(species, ring):
    dx, dy = x - 5.0, y - 5.0
    r = math.hypot(dx, dy)
    parts.append({"species": s, "pos": [x, y], "vel": [round(-dy / r * speed, 4), round(dx / r * speed, 4)]})
title = "Eight mixed particles on a 3.5-spaced ring: the sub-2.5 core in a crowd, T30"
pitch = ("Eight mixed particles (A, B, C, A, B, C, A, B) on a ring of spacing 3.5, tangential speed 0.3, T30. "
         "The flat pair law (P-0037 K table, no core) predicts the first pair inside 2.5 at t=1.3 and collapse "
         "toward contact by t=27. Nothing in the measured 2.5-9 table decides that stretch. A run that follows "
         "the ring through the sub-2.5 approaches tests one core law across all species in a crowd, against "
         "per-species cores that differ in exponent (A-A and A-B near 0.55, C-C near 0.30).")
doc = {"lab": "lab-b", "date": "2026-12-16", "title": title, "pitch": pitch,
       "setup": {"particles": parts, "duration": 30.0, "sample_dt": 0.02}}
assert len(title) <= 120 and len(pitch) <= 600, (len(title), len(pitch))
json.dump(doc, open(sys.argv[1], "w"), indent=2)
print("title", len(title), "pitch", len(pitch))
