"""Replicate divergence of round-3 pairs (2026-11-28/r3/lab-c, 001-008).
For each replicate pair, the time-resolved separation difference |sep_a(t) - sep_b(t)|
on the shared sample grid. Usage: python3 -I replicate_divergence_2026-11-29.py <repo_root>
"""
import json, math, sys
from pathlib import Path
root = Path(sys.argv[1])
def seps(rid):
    r = json.loads((root / "results/2026-11-28/r3/lab-c" / f"{rid}.json").read_text())
    return [(s["t"], math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"])) for s in r["samples"]]
for a, b in [("001", "002"), ("003", "004"), ("005", "006"), ("007", "008")]:
    sa, sb = seps(a), seps(b)
    diffs = [(t, abs(ra - rb)) for (t, ra), (_, rb) in zip(sa, sb)]
    early = [d for t, d in diffs if t <= 1.0]
    late = [d for t, d in diffs if t > 1.5]
    first_big = next((t for t, d in diffs if d > 0.5), None)
    print(f"{a}/{b}: max|diff| t<=1.0 = {max(early):.3f}; t>1.5 = {max(late):.3f}; "
          f"first t with |diff|>0.5: {first_big}; max sep a/b = {max(r for _, r in sa):.2f}/{max(r for _, r in sb):.2f}")
