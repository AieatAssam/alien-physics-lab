"""Design three in-domain review runs for P-0060 (lab-keystone pair-sum law).

Domain (P-0060 claim): species A/B/C, N <= 8, EVERY initial pairwise separation in [3.5, 9], any velocity, T <= 30.
Design: random configurations with all pair distances in [3.6, 8.8] (margin inside the domain),
inside the chamber with a 0.5 wall margin, speeds 0.3 to 0.9 in random directions, mixed species.
Seeds fixed before filing. Prints the check results and writes JSON setups to argv[2].
Usage: python3 -I design_review_P0060_2027-01-02.py <repo_root> <out_json>
"""
import json, math, random, sys

out_path = sys.argv[2]
SPEC = {"A": 1, "B": 1, "C": 1}
DOM_LO, DOM_HI = 3.5, 9.0
MARGIN_LO, MARGIN_HI = 3.6, 8.8
L = 10.0


def _penalty_grad(pos, lo, hi):
    n = len(pos)
    P = 0.0
    G = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = pos[j][0] - pos[i][0]
            dy = pos[j][1] - pos[i][1]
            d = math.hypot(dx, dy) + 1e-12
            e = d - lo if d < lo else (d - hi if d > hi else 0.0)
            if e != 0.0:
                P += e * e
                gx, gy = e * dx / d, e * dy / d
                G[j][0] += 2 * gx; G[j][1] += 2 * gy
                G[i][0] -= 2 * gx; G[i][1] -= 2 * gy
    return P, G


def sample(seed, n, species):
    """Penalty descent so every pair distance lies in [MARGIN_LO, MARGIN_HI]; seeds fixed before filing."""
    rng = random.Random(seed)
    for _attempt in range(200):
        pos = [[rng.uniform(1, 9), rng.uniform(1, 9)] for _ in range(n)]
        for _it in range(3000):
            P, G = _penalty_grad(pos, MARGIN_LO, MARGIN_HI)
            if P < 1e-12:
                break
            for i in range(n):
                pos[i][0] = min(9.5, max(0.5, pos[i][0] - 0.05 * G[i][0]))
                pos[i][1] = min(9.5, max(0.5, pos[i][1] - 0.05 * G[i][1]))
        P, _ = _penalty_grad(pos, MARGIN_LO, MARGIN_HI)
        if P < 1e-10:
            parts = []
            for k in range(n):
                s = rng.uniform(0.3, 0.9)
                th = rng.uniform(0, 2 * math.pi)
                parts.append({"species": species[k], "pos": [round(pos[k][0], 4), round(pos[k][1], 4)],
                              "vel": [round(s * math.cos(th), 4), round(s * math.sin(th), 4)]})
            return parts
    raise RuntimeError("no configuration found for seed %d" % seed)


def check(parts):
    n = len(parts)
    assert 1 <= n <= 8
    assert all(p["species"] in SPEC for p in parts)
    seps = []
    for i in range(n):
        for j in range(i + 1, n):
            d = math.dist(parts[i]["pos"], parts[j]["pos"])
            seps.append(d)
            assert DOM_LO <= d <= DOM_HI, d
    for p in parts:
        assert 0 <= p["pos"][0] <= L and 0 <= p["pos"][1] <= L
    return min(seps), max(seps)


designs = {
    "001": sample(20270102, 8, ["A", "B", "C", "A", "C", "B", "A", "C"]),
    "002": sample(20270103, 8, ["C", "C", "A", "B", "A", "C", "B", "A"]),
    "003": sample(20270104, 3, ["A", "C", "B"]),
}
result = {}
for k, parts in designs.items():
    lo, hi = check(parts)
    n = len(parts)
    cost = 1 + 0.02 * n * 30.0
    print(k, "N", n, "min sep %.3f max sep %.3f cost %.2f" % (lo, hi, cost))
    result[k] = {"particles": parts, "duration": 30.0, "sample_dt": 0.05, "cost": cost,
                 "min_sep": round(lo, 3), "max_sep": round(hi, 3)}
with open(out_path, "w") as f:
    json.dump(result, f, indent=1)
print("total cost", sum(v["cost"] for v in result.values()))
