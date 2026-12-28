"""Round-1 design (lab-b, 2026-12-28). Research account, 40 credit allowance.
Question: does the P-0055 pair-sum law (pairwise, separations in [3.5, 9]) extend to 5 and 8 particles
when every initial pair is in [3.5, 9]? Plus exact repeats to test whether identical 8-body setups repeat.
Usage: python3 -I design_wide_multibody_2026-12-28.py <out_dir>   (out_dir = <repo>/out)
Cost check: cost = 1 + 0.02 * n * T.
"""
import json, math, os, random, sys

OUT = sys.argv[1]
LAB = "lab-b"
DATE, RND = "2026-12-28", "r1"
SPECIES = ["A", "B", "C"]
K = 0.02
rng = random.Random(20261228)


def _relax(n, lo, hi, iters=4000):
    """Position-based relaxation: push pairs into [lo, hi], keep points inside [0.6, 9.4]."""
    pts = [[rng.uniform(0.6, 9.4), rng.uniform(0.6, 9.4)] for _ in range(n)]
    for _ in range(iters):
        worst = 0.0
        for i in range(n):
            for j in range(i + 1, n):
                dx, dy = pts[j][0] - pts[i][0], pts[j][1] - pts[i][1]
                d = math.hypot(dx, dy) or 1e-9
                if d < lo:
                    c = (lo - d) / 2 * 1.02
                elif d > hi:
                    c = (hi - d) / 2 * 1.02
                else:
                    continue
                ux, uy = dx / d, dy / d
                pts[i][0] -= c * ux; pts[i][1] -= c * uy
                pts[j][0] += c * ux; pts[j][1] += c * uy
                worst = max(worst, abs(c))
        for q in pts:
            q[0] = min(9.4, max(0.6, q[0])); q[1] = min(9.4, max(0.6, q[1]))
        if worst < 1e-6:
            break
    ok = all(lo - 1e-6 <= math.dist(pts[i], pts[j]) <= hi + 1e-6
             for i in range(n) for j in range(i + 1, n))
    return pts if ok else None


def layout(n, lo=3.5, hi=9.0, vmin=0.2, vmax=1.0):
    """n particles, all pairwise distances in [lo, hi], all three species present, moving."""
    pts = None
    for _ in range(500):
        pts = _relax(n, lo + 0.05, hi - 0.05)
        if pts is not None:
            break
    if pts is None:
        raise RuntimeError("no layout found for n=%d" % n)
    sp = [SPECIES[i % 3] for i in range(n)]
    rng.shuffle(sp)
    parts = []
    for p, s in zip(pts, sp):
        v = rng.uniform(vmin, vmax)
        th = rng.uniform(0, 2 * math.pi)
        parts.append({"species": s, "pos": [round(p[0], 4), round(p[1], 4)],
                      "vel": [round(v * math.cos(th), 4), round(v * math.sin(th), 4)]})
    return parts


def min_pair(parts):
    return min(math.dist(a["pos"], b["pos"]) for i, a in enumerate(parts) for b in parts[i + 1:])


def max_pair(parts):
    return max(math.dist(a["pos"], b["pos"]) for i, a in enumerate(parts) for b in parts[i + 1:])


def make(idx, parts, T, purpose, dt=0.05):
    cost = 1 + K * len(parts) * T
    assert cost <= 40
    rid = f"{DATE}/{RND}/{LAB}/{idx:03d}"
    req = {
        "request_id": rid, "lab": LAB, "account": "research", "purpose": purpose,
        "setup": {"particles": parts, "duration": float(T), "sample_dt": dt},
        "instruments": ["tracker", "census"],
    }
    return rid, req, cost


plan = []
W8 = [layout(8) for _ in range(3)]
W5 = [layout(5) for _ in range(3)]
P2 = [[{"species": "A", "pos": [2.0, 2.5], "vel": [0.4, 0.2]},
       {"species": "B", "pos": [6.3, 4.4], "vel": [-0.3, 0.1]}]]
assert len(P2[0]) == 2 and abs(math.dist(P2[0][0]["pos"], P2[0][1]["pos"]) - math.hypot(4.3, 1.9)) < 1e-9

plan.append((W8[0], 30, "Wide-spacing 8-body test of P-0055 pair-sum: all pairs 3.5 to 9, mixed A/B/C, moving, T 30. Extension question: does the pairwise law hold at N=8 when no pair starts near contact?"))
plan.append((W8[1], 30, "Wide-spacing 8-body test (second layout), same question as 001."))
plan.append((W8[2], 30, "Wide-spacing 8-body test (third layout), same question as 001."))
plan.append((W8[0], 30, "Exact repeat of 001 (identical setup). Repeatability of an 8-body run with no close start: does the same input reproduce the same trajectory?"))
plan.append((W5[0], 30, "Wide-spacing 5-body test, all pairs 3.5 to 9, mixed species, moving, T 30."))
plan.append((W5[1], 30, "Wide-spacing 5-body test (second layout), same question as 005."))
plan.append((W5[2], 30, "Wide-spacing 5-body test (third layout), same question as 005."))
plan.append((P2[0], 30, "Two-body A-B pair at separation 4.7, moving, T 30. Tests the pair law for a species pair not yet replicated at T 30 by us."))
plan.append((P2[0], 30, "Exact repeat of 008 (identical setup). Repeatability check for a clean two-body run."))

reqs, total = [], 0.0
for i, (parts, T, purpose) in enumerate(plan, start=1):
    n = len(parts)
    if n >= 3:
        assert min_pair(parts) >= 3.5 - 1e-9 and max_pair(parts) <= 9.0 + 1e-9, ("out of P-0055 range", i)
    rid, req, cost = make(i, parts, T, purpose)
    total += cost
    reqs.append((rid, req, cost))

assert total <= 40.0 + 1e-9, total
for rid, req, cost in reqs:
    p = os.path.join(OUT, "requests", DATE, RND, LAB, rid.split("/")[-1] + ".json")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")
    print(rid, "n=%d" % len(req["setup"]["particles"]), "T=%g" % req["setup"]["duration"],
          "cost=%.1f" % cost, "min_pair=%.2f" % (min_pair(req["setup"]["particles"]) if len(req["setup"]["particles"]) > 1 else float("nan")))
print("total cost %.1f of 40" % total)
