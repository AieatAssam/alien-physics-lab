"""Round 3, 2026-12-31 (lab-keystone). Fresh, independent layouts for the P-0057 pair-sum law at N = 5, 6, 8.
All initial pairwise separations in [3.6, 8.9]; walls [0.5, 9.5]. Mixed A/B/C, moving, T 30 (N=6 at T 30 too).
Pre-registers predictions from the P-0057 model with N_MAX lifted, before filing.
Run: python3 -B -I design_r3_2026-12-31.py   (writes requests to out/requests and prereg json next to this file)
"""
import importlib.util, json, math, os, random

BASE = "/home/runner/work/alien-physics-lab/alien-physics-lab"
OUT = f"{BASE}/out"
spec = importlib.util.spec_from_file_location("p57", f"{BASE}/papers/P-0057/model.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.N_MAX = 8
m.DOM_LO, m.DOM_HI = 3.5, 9.0
DLO, DHI = 3.6, 8.9
DUR, DT, COST_K = 30.0, 0.1, 0.02

# (N, species pattern, seed) in file order
RUNS = [
    (8, "BACBCABC", 11),
    (8, "CCABABCA", 12),
    (8, "ABCBACBA", 13),
    (8, "CABACBCA", 14),
    (5, "BCAAB", 15),
    (5, "CABCA", 16),
    (6, "ACBBCA", 17),
]


def layout(n, seed):
    rnd = random.Random(seed * 104729 + n)
    for _attempt in range(20000):
        pts = [[rnd.uniform(1.0, 9.0), rnd.uniform(1.0, 9.0)]]
        ok = True
        while len(pts) < n and ok:
            placed = False
            for _ in range(2000):
                c = pts[rnd.randrange(len(pts))]
                ang, rad = rnd.uniform(0, 2 * math.pi), rnd.uniform(DLO, DHI)
                p = [c[0] + rad * math.cos(ang), c[1] + rad * math.sin(ang)]
                if not (0.5 <= p[0] <= 9.5 and 0.5 <= p[1] <= 9.5):
                    continue
                if all(DLO <= math.dist(p, q) <= DHI for q in pts):
                    pts.append(p)
                    placed = True
                    break
            ok = placed
        if len(pts) == n:
            return [[round(x, 3), round(y, 3)] for x, y in pts]
    raise RuntimeError(f"no layout for n={n} seed={seed}")


def build(n, pattern, seed):
    rnd = random.Random(seed * 7919 + n)
    pos = layout(n, seed)
    parts = []
    for k, (x, y) in enumerate(pos):
        speed = rnd.uniform(0.3, 0.9)
        ang = rnd.uniform(0, 2 * math.pi)
        parts.append({"species": pattern[k], "pos": [x, y],
                      "vel": [round(speed * math.cos(ang), 3), round(speed * math.sin(ang), 3)]})
    return parts


def check_domain(parts):
    d = [math.dist(parts[i]["pos"], parts[j]["pos"]) for i in range(len(parts)) for j in range(i + 1, len(parts))]
    return min(d), max(d)


def main():
    req_dir = f"{OUT}/requests/2026-12-31/r3/lab-keystone"
    os.makedirs(req_dir, exist_ok=True)
    prereg = {}
    total = 0.0
    for idx, (n, pat, seed) in enumerate(RUNS, start=1):
        parts = build(n, pat, seed)
        dmin, dmax = check_domain(parts)
        assert len(parts) == n and dmin >= 3.5 and dmax <= 9.0, (n, dmin, dmax)
        setup = {"particles": parts, "duration": DUR, "sample_dt": DT}
        samples = m.predict(setup)
        last = samples[-1]
        mins = min(min(math.dist(p["pos"], q["pos"]) for p in s["particles"] for q in s["particles"] if p["id"] < q["id"])
                   for s in samples)
        cost = 1 + COST_K * n * DUR
        total += cost
        rid = f"2026-12-31/r3/lab-keystone/{idx:03d}"
        req = {
            "request_id": rid,
            "lab": "lab-keystone",
            "account": "research",
            "purpose": (f"Pre-registered P-0057 law test at N={n}, fresh layout (seed {seed}), mixed A/B/C moving, "
                        f"T 30, pairwise min {dmin:.2f}, max {dmax:.2f}. Prediction: analysis/prereg_r3_2026-12-31.json. "
                        f"Cost {cost:.2f}."),
            "setup": setup,
            "instruments": ["tracker", "census"],
        }
        with open(f"{req_dir}/{idx:03d}.json", "w") as f:
            json.dump(req, f, indent=2)
            f.write("\n")
        prereg[rid] = {"N": n, "species": pat, "duration": DUR, "sample_dt": DT,
                       "pair_min": round(dmin, 3), "pair_max": round(dmax, 3),
                       "pred_min_sep_over_run": round(mins, 3), "cost_est": cost,
                       "pred_final": last["particles"]}
        print(rid, n, pat, round(dmin, 2), round(dmax, 2), "pred_min_sep", round(mins, 2), "cost", round(cost, 2))
    with open(f"{os.path.dirname(os.path.abspath(__file__))}/prereg_r3_2026-12-31.json", "w") as f:
        json.dump(prereg, f, indent=1)
    print("total cost", round(total, 2))


if __name__ == "__main__":
    main()
