"""Plumbline round 1 requests, 2026-11-30 (research account, tracker only).
Out-of-sample tests of the mass-weighted charge law (g_ij = q_i q_j, q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}),
pre-registered before any result:
  predictions for g (F = g K(r) / r^2.5, K = A-A table): AB +0.50, AC -0.50, BC -0.25, BB +0.25, AA +1.00,
  CC: +0.25 (q_C^2) or +0.30 (the CC fit of 2026-11-29/r3/003). CC is the open case.
r1: six pairs at separation 7, direction (0.6, 0.8), T = 4.
r2: six pairs at separation 4, direction (0.8, -0.6), T = 3 (second separation, second orientation).
r3: CC horizontal and diagonal at separation 5, T = 4 (orientation check on CC); ABAB square of side 4, T = 3 (N = 4, AB and AA/BB pairs only).
Run from repo root: python3 -I out/labs/lab-a/analysis/make_2026-11-30_requests.py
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
C0, D1 = [5.0, 5.0], [0.6, 0.8]
D2 = [0.8, -0.6]
SPECIES = [("A", "B"), ("A", "C"), ("B", "C"), ("B", "B"), ("C", "C"), ("A", "A")]
for i, (a, b) in enumerate(SPECIES, 1):
    write("r1", i, pair(a, b, C0, D1, 7.0), 4.0,
          f"Out-of-sample {a}-{b} pair, separation 7, direction (0.6, 0.8), at rest, T 4. Pre-registered g: see analysis script header.")
for i, (a, b) in enumerate(SPECIES, 1):
    write("r2", i, pair(a, b, C0, D2, 4.0), 3.0,
          f"Second separation and orientation: {a}-{b} pair, separation 4, direction (0.8, -0.6), at rest, T 3.")
write("r3", 1, pair("C", "C", C0, [1.0, 0.0], 5.0), 4.0, "CC horizontal, separation 5, at rest, T 4 (CC orientation check).")
write("r3", 2, pair("C", "C", C0, [1.0, 1.0], 5.0), 4.0, "CC diagonal, separation 5, at rest, T 4 (CC orientation check, replicate of 001 in orientation).")
sq = [("A", [3.0, 3.0]), ("B", [7.0, 3.0]), ("A", [7.0, 7.0]), ("B", [3.0, 7.0])]
write("r3", 3, [{"species": s, "pos": p, "vel": [0.0, 0.0]} for s, p in sq], 3.0,
      "ABAB square side 4, at rest, T 3. N = 4 additivity test with AB, AA and BB pairs only (no C).")
