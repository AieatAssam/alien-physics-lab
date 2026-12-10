"""Round-2 requests (2026-12-10), lab-vernier. Writes out/requests/2026-12-10/r2/lab-vernier/NNN.json.
Research account, tracker, two particles at rest. Purpose: map the pair strength K(r) at separations 1.5 and 2.0
(notebook open question 4: AC K(r) is not constant-K; BC needs a second separation) and get attractive K at 1.5 before contact.
Cost = 1 + 0.02 * 2 * T: T 0.6 -> 1.024, T 0.3 -> 1.012. Total about 8.2 of 15.6 remaining research credits."""
import json, os

OUT = "/home/runner/work/alien-physics-lab/alien-physics-lab/out/requests/2026-12-10/r2/lab-vernier"
os.makedirs(OUT, exist_ok=True)


def P(sp, x, y, vx=0.0, vy=0.0):
    return {"species": sp, "pos": [x, y], "vel": [vx, vy]}


def pair_h(sp1, sp2, r, c=(5.0, 5.0)):
    return [P(sp1, c[0] - r / 2, c[1]), P(sp2, c[0] + r / 2, c[1])]


def pair_v(sp1, sp2, r, c=(5.0, 5.0)):
    return [P(sp1, c[0], c[1] - r / 2), P(sp2, c[0], c[1] + r / 2)]


reqs = [
    ("Two-body AC at rest, separation 1.5 horizontal, T 0.6: repulsive A-C strength at 1.5 (K(r) for AC, open question 4).", pair_h("A", "C", 1.5), 0.6),
    ("Two-body AC at rest, separation 2.0 horizontal, T 0.6: repulsive A-C strength at 2.0.", pair_h("A", "C", 2.0), 0.6),
    ("Two-body AC at rest, separation 1.5 vertical, T 0.6: orientation check of the AC 1.5 result (isotropy).", pair_v("A", "C", 1.5), 0.6),
    ("Two-body BC at rest, separation 1.5 horizontal, T 0.6: repulsive B-C strength at 1.5 (second separation for BC K(r)).", pair_h("B", "C", 1.5), 0.6),
    ("Two-body BC at rest, separation 2.0 horizontal, T 0.6: repulsive B-C strength at 2.0.", pair_h("B", "C", 2.0), 0.6),
    ("Two-body AB at rest, separation 1.5 horizontal, T 0.3: attractive A-B strength at 1.5, short window before approach.", pair_h("A", "B", 1.5), 0.3),
    ("Two-body AA at rest, separation 1.5 horizontal, T 0.3: attractive A-A strength at 1.5, short window.", pair_h("A", "A", 1.5), 0.3),
    ("Two-body CC at rest, separation 1.5 horizontal, T 0.3: attractive C-C strength at 1.5, short window.", pair_h("C", "C", 1.5), 0.3),
]

total = 0.0
for k, (purpose, parts, T) in enumerate(reqs, start=1):
    req = {
        "request_id": f"2026-12-10/r2/lab-vernier/{k:03d}",
        "lab": "lab-vernier",
        "account": "research",
        "purpose": purpose[:500],
        "setup": {"particles": parts, "duration": T, "sample_dt": round(T / 200, 9)},
        "instruments": ["tracker"],
    }
    with open(os.path.join(OUT, f"{k:03d}.json"), "w") as f:
        json.dump(req, f, indent=2)
    cost = 1 + 0.02 * len(parts) * T
    total += cost
    print(f"{k:03d} n={len(parts)} T={T} cost={cost:.3f}")
print("total", round(total, 3))
