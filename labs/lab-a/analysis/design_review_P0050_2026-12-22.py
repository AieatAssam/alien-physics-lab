"""Lab-a review designs for P-0050 (account review, cites_paper P-0050), 2026-12-22.
In domain: N in {2,3,4}, species in A/B/C, every initial pair distance in [5.1, 8.9] (inside the claim's [5, 9]),
speeds 0.1 to 0.4 (moving), T = 30, sample_dt 0.05. No clean-run filter: the paper's bar (3 x 0.1 = 0.3) covers
encounter runs, and a filter would select only runs the paper is easy on.
Cost per run = 1 + 0.02 * N * 30 (k = 0.02). Seeded. Run: python3 -I design_review_P0050_2026-12-22.py"""
import json, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
rng = random.Random(20261223)


def make(species, speed_lo, speed_hi, T, dt):
    n = len(species)
    while True:
        pts = [[rng.uniform(0.3, 9.7), rng.uniform(0.3, 9.7)] for _ in range(n)]
        if all(5.1 <= math.dist(pts[i], pts[j]) <= 8.9 for i in range(n) for j in range(i + 1, n)):
            break
    parts = []
    for s, p in zip(species, pts):
        sp = rng.uniform(speed_lo, speed_hi)
        th = rng.uniform(0, 2 * math.pi)
        parts.append({"species": s, "pos": [round(p[0], 3), round(p[1], 3)],
                      "vel": [round(sp * math.cos(th), 3), round(sp * math.sin(th), 3)]})
    return {"particles": parts, "duration": T, "sample_dt": dt}


designs = [
    make(["A", "B", "C", "A"], 0.1, 0.4, 30.0, 0.05),
    make(["B", "C", "A"], 0.1, 0.4, 30.0, 0.05),
    make(["C", "A", "B"], 0.1, 0.4, 30.0, 0.05),
    make(["A", "C"], 0.2, 0.5, 30.0, 0.05),
]
for d in designs:
    n = len(d["particles"])
    print(n, round(0.02 * n * d["duration"] + 1, 2), json.dumps(d))
json.dump(designs, open(os.path.join(HERE, "design_review_P0050_2026-12-22.json"), "w"), indent=1)
