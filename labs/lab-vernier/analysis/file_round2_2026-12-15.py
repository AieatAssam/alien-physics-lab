"""File 2026-12-15 round 2 research requests (A-B short-range scan + one moving A-B orbit).
Usage: python3 -I file_round2_2026-12-15.py <out_root>
Writes out/requests/2026-12-15/r2/lab-vernier/00N.json. Account research. Ids are checked to be free.
"""
import json, os, sys

out_root = sys.argv[1]
d = os.path.join(out_root, "requests", "2026-12-15", "r2", "lab-vernier")
os.makedirs(d, exist_ok=True)


def P(sp, pos, vel):
    return {"species": sp, "pos": pos, "vel": vel}


def req(n, purpose, parts, T):
    return {
        "request_id": f"2026-12-15/r2/lab-vernier/{n:03d}",
        "lab": "lab-vernier",
        "account": "research",
        "purpose": purpose,
        "setup": {"particles": parts, "duration": T, "sample_dt": round(T / 2000, 9)},
        "instruments": ["tracker"],
    }


reqs = [
    req(1, "Round 2 A-B short-range scan: A-B at rest, sep 2.0 horizontal, T 2. Fits K(r) of the A-B pair at r=2.",
        [P("A", [3.0, 5.0], [0, 0]), P("B", [5.0, 5.0], [0, 0])], 2.0),
    req(2, "Round 2 A-B short-range scan: A-B at rest, sep 3.0 horizontal, T 2. K(r) at r=3.",
        [P("A", [3.0, 5.0], [0, 0]), P("B", [6.0, 5.0], [0, 0])], 2.0),
    req(3, "Round 2 A-B short-range scan: A-B at rest, sep 4.0 horizontal, T 2.5. K(r) at r=4.",
        [P("A", [3.0, 5.0], [0, 0]), P("B", [7.0, 5.0], [0, 0])], 2.5),
    req(4, "Round 2 A-B far-side scan: A-B at rest, sep 6.0 horizontal, T 2.5. Checks the 5-7 band that is validated for A-C.",
        [P("A", [2.0, 5.0], [0, 0]), P("B", [8.0, 5.0], [0, 0])], 2.5),
    req(5, "Round 2 replicate of r2 scan at sep 2.5, VERTICAL orientation, T 1.5. Tests isotropy of the A-B short-range law vs r1/002 (horizontal).",
        [P("A", [5.0, 2.5], [0, 0]), P("B", [5.0, 5.0], [0, 0])], 1.5),
    req(6, "Round 2 moving A-B orbit: sep 3.0, tangential velocities +-0.2, T 5. Motion and length test for the A-B law at short range.",
        [P("A", [3.0, 5.0], [0, 0.2]), P("B", [6.0, 5.0], [0, -0.2])], 5.0),
]

for r in reqs:
    path = os.path.join(d, r["request_id"].split("/")[-1] + ".json")
    if os.path.exists(path):
        raise SystemExit(f"id taken: {path}")
    with open(path, "w") as f:
        json.dump(r, f, indent=2)
        f.write("\n")
    print("wrote", path)
