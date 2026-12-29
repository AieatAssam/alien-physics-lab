"""lab-c (Nullius) round 3, 2026-12-29: write research requests 001-006 (r3).

Purpose: the round-2 grazing sweep showed that attractive A-B, A-A, B-B and C-C pairs reach
a close pass (min sep 0.04 to 0.3) and then separate to 6 to 10 units, where law C keeps
them within about 4. The round-2 "capture = min sep < 0.25" criterion could not tell capture
from a close pass followed by escape. These requests use separation at fixed times instead.

Pre-registered outcomes (sep = tracker separation of particles 0 and 1):
  escape: sep at t 3.0 > 5.0 (observed in 001, 005, 007 of round 2)
  bound:  sep at t 3.0 < 4.0 (law C predicts 2 to 3.4 for these pairs)
Law C predictions are computed with the same integrator as make_requests_2026-12-29.py.

Run as: python3 -I make_requests_2026-12-29_r3.py <repo_root>
Writes under <repo_root>/out/requests/2026-12-29/r3/lab-c/.
"""
import json
import math
import os
import sys

ROOT = sys.argv[1]
REQ_DIR = os.path.join(ROOT, "out", "requests", "2026-12-29", "r3", "lab-c")

# Reuse the law C integrator from round 2 (read only).
_src = open(os.path.join(ROOT, "labs", "lab-c", "analysis", "make_requests_2026-12-29.py")).read()
_ns = {}
exec(_src[:_src.index("def law_c_min_sep")].replace("ROOT = sys.argv[1]", "ROOT = '.'"), _ns)
step = _ns["step"]


def pair(sa, sb, off, speed):
    return [
        {"species": sa, "pos": [3.0, 5.0], "vel": [speed, 0.0]},
        {"species": sb, "pos": [5.0, 5.0 + off], "vel": [-speed, 0.0]},
    ]


def law_c_run(parts, T=4.0, h=0.001):
    sp = [p["species"] for p in parts]
    pos = [list(p["pos"]) for p in parts]
    vel = [list(p["vel"]) for p in parts]
    k_end = int(round(T / h))
    seps, best = {}, (9.0, 0.0)
    for k in range(1, k_end + 1):
        pos, vel = step(pos, vel, sp, h)
        d = math.dist(pos[0], pos[1])
        t = round(k * h, 3)
        if d < best[0]:
            best = (d, t)
        if k % 10 == 0:
            seps[round(t, 2)] = d
    return best, seps


def write(idx, purpose, parts, duration, dt):
    rid = f"2026-12-29/r3/lab-c/{idx:03d}"
    doc = {
        "request_id": rid,
        "lab": "lab-c",
        "account": "research",
        "purpose": purpose[:500],
        "setup": {"particles": parts, "duration": duration, "sample_dt": dt},
        "instruments": ["tracker", "census"],
    }
    os.makedirs(REQ_DIR, exist_ok=True)
    with open(os.path.join(REQ_DIR, f"{idx:03d}.json"), "w") as fh:
        json.dump(doc, fh, indent=2)
        fh.write("\n")
    return 1 + 0.02 * len(parts) * duration


DESIGNS = [
    (1, "Replicate of 2026-12-29/r2/lab-c/001 (A-B, offset 0.4, speed 1) to test whether the post-pass escape is deterministic.",
     pair("A", "B", 0.4, 1.0)),
    (2, "A-B head-on (offset 0.0, speed 1): radial pass with no impact parameter. Tests whether a radial pair passes through the core.",
     pair("A", "B", 0.0, 1.0)),
    (3, "A-B offset 0.4 at half speed (0.5): tests whether the post-pass energy gain depends on impact speed.",
     pair("A", "B", 0.4, 0.5)),
    (4, "A-B offset 0.4 at double speed (2.0): same question at higher impact speed.",
     pair("A", "B", 0.4, 2.0)),
    (5, "A-A offset 0.4 (speed 1): repeats the near-coincident same-species pass seen at offset 0.8 in round 2 (006, min sep 0.006).",
     pair("A", "A", 0.4, 1.0)),
    (6, "C-C offset 0.4 (speed 1): lightest attractive product (m_C 0.42). Tests escape after close pass for C-C.",
     pair("C", "C", 0.4, 1.0)),
]

total = 0.0
for idx, label, parts in DESIGNS:
    (pmin, tmin), seps = law_c_run(parts)
    s2, s3 = seps.get(2.0), seps.get(3.0)
    purpose = (
        f"{label} T 4, dt 0.01. Law C: min sep {pmin:.3f} at t {tmin:.2f}; sep at t 2 {s2:.2f}, at t 3 {s3:.2f}. "
        "Pre-registered: escape if sep(t 3) > 5.0, bound if sep(t 3) < 4.0. Round-2 001 ended escaped at 9.08 (t 3)."
    )
    total += write(idx, purpose, parts, 4.0, 0.01)
    print(f"2026-12-29/r3/lab-c/{idx:03d} law C min {pmin:.3f}@{tmin:.2f} sep2 {s2:.2f} sep3 {s3:.2f}  {label[:60]}")
print(f"total cost {total:.2f}")
