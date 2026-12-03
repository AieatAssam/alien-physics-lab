"""Builds lab-b round-1 2026-12-03 files: four review-account requests citing P-0041, and the grant proposal.
Checks each review setup against papers/P-0041/model.py predict() (domain, no contact) before writing.
Usage: python3 -I build_round1_2026-12-03.py <repo_root>
"""
import importlib.util, json, math, os, sys

root = sys.argv[1]
spec = importlib.util.spec_from_file_location("p0041", root + "/papers/P-0041/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

DATE, ROUND, LAB = "2026-12-03", "r1", "lab-b"
DT = 0.002  # 1000 samples at T=2, 1500 at T=3; well under the 2000 limit


def scalene(a, b, c):
    xc = (c * c - b * b + a * a) / (2 * a)
    yc = math.sqrt(c * c - xc * xc)
    return [[2.0, 2.0], [2.0 + a, 2.0], [2.0 + xc, 2.0 + yc]]


def ring(side_pts, center):
    return [[round(center[0] + p[0], 4), round(center[1] + p[1], 4)] for p in side_pts]


def equil(side, center=(5.0, 5.0)):
    R = side / math.sqrt(3)
    return [[round(center[0] + R * math.cos(math.radians(t)), 4),
             round(center[1] + R * math.sin(math.radians(t)), 4)] for t in (90, 210, 330)]


def particles(pos):
    return [{"species": "B", "pos": [round(c, 4) for c in p], "vel": [0.0, 0.0]} for p in pos]


reviews = [
    ("001", "Scalene 4.5/5.5/6.5 B triangle at rest, T 3. Layout not tested by P-0041 (only equilateral and square). Judged against P-0041 predict(); predicted min pair sep about 2.7, so the run sits near the contact limit and tests the exclusion.",
     [[2.0, 2.0], [6.5, 2.0], [2.0 + (6.5**2 - 5.5**2 + 4.5**2) / 9, 2.0 + math.sqrt(6.5**2 - ((6.5**2 - 5.5**2 + 4.5**2) / 9)**2)]], 3.0),
    ("002", "Square side 5, N = 4, at rest, T 3. P-0041 tested this square only at T 2 (its N = 4 run). Extends the duration edge (T 3) for N = 4; zero-force null about 0.031, so the judged metric has power here.",
     [[3.0, 2.5], [8.0, 2.5], [8.0, 7.5], [3.0, 7.5]], 3.0),
    ("003", "Equilateral B triangle at side 7.1, centred (5,5), T 3. Upper edge of the stated r_range [4.0, 7.1]. Zero-force null about 0.010, below the bar, so this run tests the edge for consistency, not power.",
     equil(7.1), 3.0),
    ("004", "Rhombus with diagonals 5.6 and 7.0 (sides 4.5), N = 4, at rest, T 2. Non-square N = 4 layout, all six pair separations inside [4.0, 7.1]. Predicted min pair sep about 3.7, no contact. Zero-force null about 0.018.",
     [[5 + 3.5, 5.0], [5.0, 5 + 2.8], [5 - 3.5, 5.0], [5.0, 5 - 2.8]], 2.0),
]

out_req = os.path.join(root, "out", "requests", DATE, ROUND, LAB)
os.makedirs(out_req, exist_ok=True)
for n, purpose, pos, T in reviews:
    pos = [[round(c, 4) for c in p] for p in pos]
    setup = {"particles": particles(pos), "duration": T, "sample_dt": DT}
    # domain check against the paper's own predict()
    pred_setup = {"particles": [{"species": "B", "pos": p["pos"], "vel": p["vel"]} for p in setup["particles"]],
                  "duration": T, "sample_dt": DT}
    m.predict(pred_setup)  # raises ValueError if out of domain or predicted contact
    d0 = [math.dist(pos[i], pos[j]) for i in range(len(pos)) for j in range(i + 1, len(pos))]
    assert all(4.0 - 1e-3 <= d <= 7.1 + 1e-3 for d in d0), d0
    req = {
        "request_id": f"{DATE}/{ROUND}/{LAB}/{n}",
        "lab": LAB,
        "account": "review",
        "purpose": purpose[:500],
        "cites_paper": "P-0041",
        "setup": setup,
        "instruments": ["tracker"],
    }
    with open(os.path.join(out_req, f"{n}.json"), "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")
    print("wrote", n, "d0", [round(d, 3) for d in d0])

# Grant proposal: scalene B triangle, the untested asymmetric analogue of the P-0041 layouts.
gpos = [[round(c, 4) for c in p] for p in scalene(5.0, 6.0, 6.5)]
pitch = ("Scalene B triangle at rest (AB 5.0, BC 6.0, AC 6.5), T 3.0, tracker. The P-0041 pair sum "
         "(rho 0.3505, P-0038 K table) predicts min pair separation about 3.6, no contact. Every layout tested so far is "
         "symmetric (equilateral, square, or pair), so additivity without symmetry is untested. The judged bar (0.021) "
         "is underpowered here (zero-force null 0.0205), so the test is a trajectory fit: free scale on all pairs. "
         "Falsified if the fitted scale departs from 0.3505 by more than 3 SE, or if judged RMSE/L exceeds 0.021.")
title = "Scalene B triangle at rest (5.0, 6.0, 6.5): does pair superposition hold without symmetry?"
assert len(title) <= 120 and len(pitch) <= 600, (len(title), len(pitch))
prop = {
    "lab": LAB,
    "date": DATE,
    "title": title,
    "pitch": pitch,
    "setup": {"particles": particles(gpos), "duration": 3.0, "sample_dt": DT},
}
os.makedirs(os.path.join(root, "out", "grants", DATE, "proposals"), exist_ok=True)
with open(os.path.join(root, "out", "grants", DATE, "proposals", f"{LAB}.json"), "w") as f:
    json.dump(prop, f, indent=2)
    f.write("\n")
print("grant pitch chars", len(pitch), "title chars", len(title))
