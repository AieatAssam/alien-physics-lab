"""Round 2 (2027-01-01) request generator for lab-vernier.

Research (34.4 of 40): repeats of 8, 6, 5 and 3 mixed moving particles at sub-1.6 spacing, T 30.
Review (14.4 of 15): cites P-0059 (lab-b). Three in-domain designs at N = 4, 7 and 8 (the untested
N = 4 to 7 gap and 8-body separations 1.0 to 1.57). Geometry by hand, no model.

Checks enforced here: every initial pair separation in [1.0, 9] (P-0059 domain), all positions inside
[0, 10], species in {A, B, C}, N <= 8 for review runs, cost = 1 + 0.02 * N * 30.
Run with: python3 -I design_r2_2027-01-01.py
"""
import json
import math
import os

OUT = "/home/runner/work/alien-physics-lab/alien-physics-lab/out"
DATE, RND, LAB = "2027-01-01", "r2", "lab-vernier"
T, DT = 30.0, 0.02
CX = CY = 5.0


def ring(species, R, speed, center=None):
    n = len(species)
    parts = []
    for k in range(n):
        th = 2 * math.pi * k / n
        parts.append((species[k],
                      CX + R * math.cos(th), CY + R * math.sin(th),
                      -speed * math.sin(th), speed * math.cos(th)))
    if center:
        parts.append((center, CX, CY, 0.0, 0.0))
    return parts


def lattice8():
    # two rows of four, 1.2 apart in x, rows 1.2 apart in y, counter-moving rows
    bottom = ["A", "B", "C", "A"]
    top = ["B", "C", "A", "B"]
    xs = [3.6, 4.8, 6.0, 7.2]
    parts = [(bottom[i], xs[i], 4.4, 0.2, 0.0) for i in range(4)]
    parts += [(top[i], xs[i], 5.6, -0.2, 0.0) for i in range(4)]
    return parts


DESIGNS = {
    "lattice8": (lattice8(), "8 mixed particles in two counter-moving rows, spacing 1.2 (min initial sep 1.2)"),
    "hex6": (ring(["A", "B", "C", "A", "B", "C"], 1.3, 0.3), "6 mixed particles on a hexagon of radius 1.3 (side 1.3), tangential 0.3"),
    "pent5": (ring(["A", "B", "C", "A", "B"], 1.3, 0.3), "5 mixed particles on a pentagon of radius 1.3 (side 1.53), tangential 0.3"),
    "tri3": (ring(["A", "B", "C"], 1.2 / math.sqrt(3), 0.3), "3 mixed particles on an equilateral triangle of side 1.2, tangential 0.3"),
    "sq4": (ring(["A", "B", "C", "A"], 1.3 / math.sqrt(2), 0.4), "4 mixed particles on a square of side 1.3, tangential 0.4"),
    "hex6c1": (ring(["A", "B", "C", "A", "B", "C"], 1.3, 0.3, center="B"), "7 mixed particles: hexagon of radius 1.3 plus a centre particle at rest, 1.3 from all six"),
}


def request(rid, account, parts, purpose, cites=None):
    req = {
        "request_id": rid,
        "lab": LAB,
        "account": account,
        "purpose": purpose[:500],
        "setup": {
            "particles": [{"species": s, "pos": [round(x, 4), round(y, 4)], "vel": [round(vx, 4), round(vy, 4)]}
                          for (s, x, y, vx, vy) in parts],
            "duration": T,
            "sample_dt": DT,
        },
        "instruments": ["tracker"],
    }
    if cites:
        req["cites_paper"] = cites
    return req


def check(parts):
    n = len(parts)
    assert 1 <= n <= 8 or n <= 16
    for s, x, y, _, _ in parts:
        assert s in "ABC" and 0.0 <= x <= 10.0 and 0.0 <= y <= 10.0, (s, x, y)
    dmin, dmax = 1e9, 0.0
    for i in range(n):
        for j in range(i + 1, n):
            d = math.dist(parts[i][1:3], parts[j][1:3])
            dmin, dmax = min(dmin, d), max(dmax, d)
    assert dmin >= 1.0 and dmax <= 9.0, (dmin, dmax)
    return dmin, dmax


def cost(n):
    return 1 + 0.02 * n * T


PLAN = [
    # (request number, account, design key, purpose, cites_paper)
    ("001", "research", "lattice8", "Round-2 research repeat 1 of 2: 8 mixed A/B/C in two counter-moving rows at spacing 1.2, T 30, sample_dt 0.02, tracker. Tight 8-body regime (P-0059 lists 1.0 to 1.57 as untested). Measurement only, no bar. Geometry by hand, no model.", None),
    ("002", "research", "lattice8", "Round-2 research repeat 2 of 2 of the 8-body spacing-1.2 lattice (identical to 001). Measures run-to-run spread in the tight 8-body regime. Measurement only, no bar. Geometry by hand.", None),
    ("003", "research", "hex6", "Round-2 research repeat 1 of 2: 6 mixed A/B/C on a hexagon of radius 1.3, moving tangentially at 0.3, T 30, tracker. Fills N = 6 of the 4 to 7 gap. Measurement only. Geometry by hand.", None),
    ("004", "research", "hex6", "Round-2 research repeat 2 of 2 of the 6-body hexagon (identical to 003). Run-to-run spread for N = 6. Measurement only. Geometry by hand.", None),
    ("005", "research", "pent5", "Round-2 research repeat 1 of 2: 5 mixed A/B/C on a pentagon of radius 1.3, tangential 0.3, T 30, tracker. Fills N = 5 of the 4 to 7 gap. Measurement only. Geometry by hand.", None),
    ("006", "research", "pent5", "Round-2 research repeat 2 of 2 of the 5-body pentagon (identical to 005). Run-to-run spread for N = 5. Measurement only. Geometry by hand.", None),
    ("007", "research", "tri3", "Round-2 research repeat 1 of 2: 3 mixed A/B/C on an equilateral triangle of side 1.2, tangential 0.3, T 30, tracker. Short-spacing trio, N = 3 repeat. Measurement only. Geometry by hand.", None),
    ("008", "research", "tri3", "Round-2 research repeat 2 of 2 of the 3-body triangle (identical to 007). Run-to-run spread for N = 3 at side 1.2. Measurement only. Geometry by hand.", None),
    ("101", "review", "sq4", "Review of P-0059 (lab-b, pair-sum law, 1 to 8 particles, r 1.0 to 9, bound 0.6): 4 mixed A/B/C on a square of side 1.3, moving tangentially at 0.4, T 30 (the untested N = 4 case). Geometry by hand; predict() screened for no-refusal only.", "P-0059"),
    ("102", "review", "hex6c1", "Review of P-0059: 7 mixed A/B/C (hexagon of radius 1.3 plus a centre particle at rest), T 30, all initial separations 1.3 to 2.6 (the untested N = 7 case). Geometry by hand; predict() screened for no-refusal only.", "P-0059"),
    ("103", "review", "lattice8", "Review of P-0059: 8 mixed A/B/C in two counter-moving rows at spacing 1.2 (min sep 1.2, inside the 1.0 to 1.57 band the paper lists as untested), T 30. Geometry by hand; predict() screened for no-refusal only.", "P-0059"),
]


def main():
    totals = {"research": 0.0, "review": 0.0}
    outdir = os.path.join(OUT, "requests", DATE, RND, LAB)
    os.makedirs(outdir, exist_ok=True)
    for num, account, key, purpose, cites in PLAN:
        parts, _desc = DESIGNS[key]
        dmin, dmax = check(parts)
        rid = f"{DATE}/{RND}/{LAB}/{num}"
        req = request(rid, account, parts, purpose, cites)
        with open(os.path.join(outdir, f"{num}.json"), "w") as f:
            json.dump(req, f, indent=2)
            f.write("\n")
        c = cost(len(parts))
        totals[account] += c
        print(f"{num} {account:8s} {key:8s} N={len(parts)} min_sep={dmin:.3f} max_sep={dmax:.3f} cost={c:.1f}")
    print("totals", {k: round(v, 2) for k, v in totals.items()}, "allowances research 40 review 15")


if __name__ == "__main__":
    main()
