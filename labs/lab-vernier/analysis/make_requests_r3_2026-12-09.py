"""Round-3 requests (2026-12-09), lab-vernier. Research account, tracker only.
Purpose: separate a pair-law failure at r~0.85-1.0 from moving/three-body additivity failure.
Writes out/requests/2026-12-09/r3/lab-vernier/NNN.json."""
import json, math, os

OUT = "/home/runner/work/alien-physics-lab/alien-physics-lab/out/requests/2026-12-09/r3/lab-vernier"
os.makedirs(OUT, exist_ok=True)
H3 = math.sqrt(3) / 2


def P(sp, x, y, vx=0.0, vy=0.0):
    return {"species": sp, "pos": [x, y], "vel": [vx, vy]}


reqs = [
    ("two-body AB at rest, separation 1.0, T 0.6: pair law at the band centre over the close-approach window (was only tested to T 0.15).",
     [P("A", 4.5, 5.0), P("B", 5.5, 5.0)], 0.6),
    ("two-body AA at rest, separation 1.0, T 0.6: same-species pair law over the close-approach window.",
     [P("A", 4.5, 5.0), P("A", 5.5, 5.0)], 0.6),
    ("two-body CC at rest, separation 1.0, T 0.6: C-C pair law over the close-approach window.",
     [P("C", 4.5, 5.0), P("C", 5.5, 5.0)], 0.6),
    ("two-body AC at rest, separation 1.0, T 0.6: A-C pair law (repulsive K) over the window.",
     [P("A", 4.5, 5.0), P("C", 5.5, 5.0)], 0.6),
    ("two-body BC at rest, separation 1.0, T 0.6: B-C pair law (repulsive K) over the window.",
     [P("B", 4.5, 5.0), P("C", 5.5, 5.0)], 0.6),
    ("two-body AB co-moving at (0.1, 0), separation 1.0, T 0.6: moving pair versus the at-rest pair (request 001).",
     [P("A", 4.5, 5.0, 0.1, 0.0), P("B", 5.5, 5.0, 0.1, 0.0)], 0.6),
    ("two-body AB at rest, separation 0.85 (band edge), T 0.4: whether the table law holds at the edge of its band.",
     [P("A", 4.575, 5.0), P("B", 5.425, 5.0)], 0.4),
    ("equilateral ABC triangle at rest, side 1.0, T 0.6: three-body window at rest, to compare with the moving triangle (2026-12-09/r2/001).",
     [P("A", 4.5, 4.6), P("B", 5.5, 4.6), P("C", 5.0, 4.6 + H3)], 0.6),
    ("repeat of 2026-12-09/r2/lab-vernier/001 (equilateral ABC, side 1.0, co-moving (0.1,0)) over T 1.0: reproducibility of the early contact window.",
     [P("A", 4.5, 4.6, 0.1, 0.0), P("B", 5.5, 4.6, 0.1, 0.0), P("C", 5.0, 4.6 + H3, 0.1, 0.0)], 1.0),
]

for k, (purpose, parts, T) in enumerate(reqs, start=1):
    req = {
        "request_id": f"2026-12-09/r3/lab-vernier/{k:03d}",
        "lab": "lab-vernier",
        "account": "research",
        "purpose": purpose,
        "setup": {"particles": parts, "duration": T, "sample_dt": 0.005},
        "instruments": ["tracker"],
    }
    with open(os.path.join(OUT, f"{k:03d}.json"), "w") as f:
        json.dump(req, f, indent=2)
    cost = 1 + 0.02 * len(parts) * T
    print(k, len(parts), T, round(cost, 3))
print("total", round(sum(1 + 0.02 * len(p) * T for _, p, T in reqs), 3))
