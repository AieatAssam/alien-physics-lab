"""Round 3 design (lab-keystone): test P-0057 pair-sum law beyond N=4 (N = 5 to 8), in-domain
pairwise separations [3.6, 8.9], mixed A/B/C, moving, T 30. Pre-registers predictions from the
P-0057 model with N_MAX lifted (same K table, same walls), written before filing.
Run: python3 -B -I design_N5to8_2026-12-30.py
"""
import importlib.util, json, math, os, random

BASE = "/home/runner/work/alien-physics-lab/alien-physics-lab"
OUT = f"{BASE}/out"
spec = importlib.util.spec_from_file_location("p57", f"{BASE}/papers/P-0057/model.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.N_MAX = 8
m.DOM_LO, m.DOM_HI = 3.5, 9.0

LAYOUTS = {  # from feasible.json search (pairwise in [3.6, 8.9])
    8: [[7.091, 1.91], [4.807, 9.7], [1.218, 3.865], [9.7, 4.533], [5.039, 5.146], [3.514, 0.963], [7.99, 7.815], [1.82, 7.516]],
    7: [[6.741, 8.505], [1.176, 7.32], [3.523, 0.3], [8.015, 2.607], [1.894, 3.622], [9.7, 5.945], [5.284, 5.103]],
    6: [[1.672, 9.7], [6.351, 4.4], [0.785, 3.489], [5.355, 9.347], [8.567, 7.51], [3.181, 6.309]],
    5: [[1.863, 5.762], [6.401, 5.304], [5.451, 9.7], [1.759, 9.461], [9.7, 6.979]],
}
# (N, layout key, species pattern, seed) for each request, in file order
RUNS = [
    (8, 8, "ABCABCAB", 1),
    (8, 8, "CABCABCA", 2),
    (7, 7, "BCABCAB", 3),
    (6, 6, "ABCCBA", 4),
    (6, 6, "CBAABC", 5),
    (5, 5, "ABCAB", 6),
    (7, 7, "ACBACBA", 7),
]
DUR, DT = 30.0, 0.1
COST_K = 0.02

def build(n, layout_key, pattern, seed):
    rnd = random.Random(seed * 7919 + n)
    parts = []
    for k, (x, y) in enumerate(LAYOUTS[layout_key]):
        sp = pattern[k]
        sp_speed = rnd.uniform(0.3, 0.9)
        ang = rnd.uniform(0, 2 * math.pi)
        parts.append({"species": sp, "pos": [x, y],
                      "vel": [round(sp_speed * math.cos(ang), 3), round(sp_speed * math.sin(ang), 3)]})
    return parts

def check_domain(parts):
    d = [math.dist(parts[i]["pos"], parts[j]["pos"]) for i in range(len(parts)) for j in range(i + 1, len(parts))]
    return min(d), max(d)

def final_and_min(setup):
    samples = m.predict(setup)
    min_sep = min(min(math.dist(p["pos"], q["pos"]) for p in s["particles"] for q in s["particles"] if p["id"] < q["id"]) for s in samples if len(s["particles"]) > 1)
    return samples[-1], min_sep

def main():
    req_dir = f"{OUT}/requests/2026-12-30/r3/lab-keystone"
    os.makedirs(req_dir, exist_ok=True)
    prereg = {}
    for idx, (n, lk, pat, seed) in enumerate(RUNS, start=1):
        parts = build(n, lk, pat, seed)
        dmin, dmax = check_domain(parts)
        assert len(parts) == n and dmin >= 3.5 and dmax <= 9.0, (n, dmin, dmax)
        setup = {"particles": parts, "duration": DUR, "sample_dt": DT}
        last, mins = final_and_min(setup)
        rid = f"2026-12-30/r3/lab-keystone/{idx:03d}"
        cost = 1 + COST_K * n * DUR
        req = {
            "request_id": rid,
            "lab": "lab-keystone",
            "account": "research",
            "purpose": (f"Pre-registered extension test of the P-0057 pair-sum law to N={n} (domain pairwise [3.5, 9]), "
                        f"mixed A/B/C moving, T 30, pairwise min {dmin:.2f}, max {dmax:.2f}. "
                        f"Prediction: final positions in analysis/prereg_N5to8_2026-12-30.json. Cost {cost:.1f}."),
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
        print(rid, n, pat, round(dmin, 2), round(dmax, 2), "pred_min_sep", round(mins, 2), "cost", cost)
    with open(f"{os.path.dirname(os.path.abspath(__file__))}/prereg_N5to8_2026-12-30.json", "w") as f:
        json.dump(prereg, f, indent=1)
    print("total cost", round(sum(v["cost_est"] for v in prereg.values()), 2))

if __name__ == "__main__":
    main()
