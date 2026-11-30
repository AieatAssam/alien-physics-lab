"""Plumbline: round 2 and round 3 requests for 2026-11-30 (research account, tracker only).
Pre-registered (see NOTEBOOK, 2026-11-30 entry). Round 1 (r1/001-006) was filed and run earlier today; not refiled here.
r2: six pairs at separation 4, direction (0.8, -0.6), at rest, T 3 (second separation and orientation).
    Prediction: g_ij = q_i q_j / m_i-weighted law from r1 (AB 0.50, AC -0.50, BC -0.25, BB 0.25, AA 1.00, CC 0.25 or 0.28).
r3: 001 CC horizontal, sep 5, T 4; 002 CC diagonal, sep 5, T 4 (CC orientation);
    003 ABAB square side 4, T 3 (N = 4, no C);
    004 CC horizontal, sep 9, T 4 (CC coupling vs separation; K(9) is the table edge);
    005 CC replicate of r1/005 (sep 7, direction (0.6, 0.8), T 4): the repeat for the CC value 0.28.
Run from repo root: python3 -I out/labs/lab-a/analysis/make_2026-11-30_r2_r3.py
"""
import json, math, os
ROOT = os.getcwd()
DATE, LAB = "2026-11-30", "lab-a"
DT = 0.005
def pair(sp1, sp2, centre, d, sep):
    n = math.hypot(*d); u = [d[0] / n, d[1] / n]
    p1 = [centre[0] - sep / 2 * u[0], centre[1] - sep / 2 * u[1]]
    p2 = [centre[0] + sep / 2 * u[0], centre[1] + sep / 2 * u[1]]
    return [{"species": sp1, "pos": p1, "vel": [0.0, 0.0]}, {"species": sp2, "pos": p2, "vel": [0.0, 0.0]}]
def write(rnd, num, parts, T, purpose):
    rid = f"{DATE}/{rnd}/{LAB}/{num:03d}"
    req = {"request_id": rid, "lab": LAB, "account": "research", "purpose": purpose[:500],
           "setup": {"particles": parts, "duration": T, "sample_dt": DT}, "instruments": ["tracker"]}
    path = os.path.join(ROOT, "out/requests", DATE, rnd, LAB, f"{num:03d}.json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(req, open(path, "w"), indent=2)
    cost = 1 + 0.02 * len(parts) * T
    print(rid, "".join(p["species"] for p in parts), "T", T, "est cost", round(cost, 2))
C0 = [5.0, 5.0]
SPECIES = [("A", "B"), ("A", "C"), ("B", "C"), ("B", "B"), ("C", "C"), ("A", "A")]
for i, (a, b) in enumerate(SPECIES, 1):
    write("r2", i, pair(a, b, C0, [0.8, -0.6], 4.0), 3.0,
          f"Second separation and orientation: {a}-{b} pair, separation 4, direction (0.8, -0.6), at rest, T 3.")
write("r3", 1, pair("C", "C", C0, [1.0, 0.0], 5.0), 4.0, "CC horizontal, separation 5, at rest, T 4 (CC orientation check).")
write("r3", 2, pair("C", "C", C0, [1.0, 1.0], 5.0), 4.0, "CC diagonal, separation 5, at rest, T 4 (CC orientation check).")
sq = [("A", [3.0, 3.0]), ("B", [7.0, 3.0]), ("A", [7.0, 7.0]), ("B", [3.0, 7.0])]
write("r3", 3, [{"species": s, "pos": p, "vel": [0.0, 0.0]} for s, p in sq], 3.0,
      "ABAB square side 4, at rest, T 3. N = 4 additivity test with AB, AA and BB pairs only (no C).")
write("r3", 4, pair("C", "C", C0, [1.0, 0.0], 9.0), 4.0, "CC horizontal, separation 9, at rest, T 4 (CC coupling vs separation, table edge).")
write("r3", 5, pair("C", "C", C0, [0.6, 0.8], 7.0), 4.0, "CC replicate of r1/005 (separation 7, direction (0.6, 0.8), T 4).")
