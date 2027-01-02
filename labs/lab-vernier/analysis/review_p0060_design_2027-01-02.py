"""Design of lab-vernier's review runs for P-0060 (lab-keystone). Written 2027-01-02 round 2, before any result.

Domain check: every initial pairwise separation in [3.5, 9], species A/B/C, N <= 8.
Geometry found by penalty search (8 points with all pairs in [3.5, 9] exists but is tight).
Velocities: fixed seeds, speeds 0.3 to 0.9, some pairs aimed at each other so that the run reaches contact.
Also runs P-0060 predict() to confirm no refusal and reports predicted minimum pair separation.
"""
import itertools, json, math, random, sys, importlib.util, os

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = sys.argv[1]  # path to papers/P-0060/model.py
OUT = sys.argv[2]    # out/requests/2027-01-02/r2/lab-vernier

def in_domain(parts):
    pts = [p["pos"] for p in parts]
    ds = [math.dist(a, b) for a, b in itertools.combinations(pts, 2)]
    return min(ds) >= 3.5 and max(ds) <= 9.0 and all(p["species"] in "ABC" for p in parts), min(ds), max(ds)

def pen(p):
    s = 0.0
    for a, b in itertools.combinations(p, 2):
        d = math.dist(a, b)
        if d < 3.55: s += (3.55 - d) ** 2
        if d > 8.9: s += (d - 8.9) ** 2
    return s

def geometry(n, seed, lo=0.8, hi=9.2):
    rnd = random.Random(seed)
    p = [(rnd.uniform(lo, hi), rnd.uniform(lo, hi)) for _ in range(n)]
    cur, step = pen(p), 0.6
    for it in range(80000):
        if cur == 0.0: break
        i = rnd.randrange(n)
        q = list(p)
        q[i] = (min(hi, max(lo, q[i][0] + rnd.gauss(0, step))), min(hi, max(lo, q[i][1] + rnd.gauss(0, step))))
        v = pen(q)
        if v <= cur: p, cur = q, v
        if it % 5000 == 4999: step *= 0.8
    return p if cur == 0.0 else None

def velocities(pos, seed):
    rnd = random.Random(seed)
    out = []
    for _ in pos:
        sp = rnd.uniform(0.3, 0.9); th = rnd.uniform(0, 2 * math.pi)
        out.append([round(sp * math.cos(th), 4), round(sp * math.sin(th), 4)])
    return out

def build(species, pos, vel):
    return [{"species": s, "pos": [round(x, 4), round(y, 4)], "vel": v} for s, (x, y), v in zip(species, pos, vel)]

spec = importlib.util.spec_from_file_location("p0060", MODEL)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

designs = []
# Design 1: 8 mixed, interior geometry, seed-fixed velocities.
g8a = geometry(8, 11)
species8a = ["A", "B", "C", "A", "B", "C", "A", "B"]
designs.append(("8-body A", species8a, g8a, velocities(g8a, 101), 30.0))
# Design 2: 8 mixed, different geometry seed, species order shifted (mix of A-C pairs).
g8b = geometry(8, 23)
species8b = ["C", "A", "B", "B", "C", "A", "A", "C"]
designs.append(("8-body B", species8b, g8b, velocities(g8b, 202), 30.0))
# Design 3: 3 mixed, head-on approach from 3.6 (A-B attract), C at 5.8 from both.
g3 = [(2.0, 2.0), (5.6, 2.0), (3.8, 7.5)]
sp3 = ["A", "B", "C"]
v3 = [[0.9, 0.0], [-0.9, 0.0], [0.0, 0.3]]
designs.append(("3-body head-on", sp3, g3, v3, 30.0))

summary = []
for name, species, pos, vel, T in designs:
    parts = build(species, pos, vel)
    ok, dmin, dmax = in_domain(parts)
    samples = m.predict({"particles": parts, "duration": T, "sample_dt": 0.03})
    # predicted minimum pair separation within the run (model's own, not a measurement)
    mind = min(math.dist(s["particles"][i]["pos"], s["particles"][j]["pos"])
               for s in samples for i, j in itertools.combinations(range(len(parts)), 2))
    summary.append({"name": name, "in_domain": ok, "init_min_sep": round(dmin, 3), "init_max_sep": round(dmax, 3),
                    "N": len(parts), "T": T, "pred_min_pair_sep_in_run": round(mind, 3), "n_samples": len(samples)})
    print(json.dumps(summary[-1]))
    if ok:
        # Request files are written only for in-domain designs (rule 24).
        # Ids: r2/lab-vernier/002 and 003 (8-body, review), 004 (3-body, review).
        idx = {"8-body A": "002", "8-body B": "003", "3-body head-on": "004"}[name]
        req = {
            "request_id": f"2027-01-02/r2/lab-vernier/{idx}",
            "lab": "lab-vernier",
            "account": "review",
            "cites_paper": "P-0060",
            "purpose": (f"Review of P-0060 (lab-keystone) at its domain edge: {len(parts)} moving mixed A/B/C particles, "
                        f"all initial pairs in [3.5, 9], speeds 0.3-0.9, T 30, runs into close contact. "
                        "Tests the full-run bound of 0.6 RMSE/L. Prediction: full-run RMSE/L <= 0.6, t<=2 error <= 0.03."),
            "setup": {"particles": parts, "duration": T, "sample_dt": 0.03},
            "instruments": ["tracker"],
        }
        assert len(req["purpose"]) <= 500
        path = os.path.join(OUT, f"{idx}.json")
        with open(path, "w") as f:
            json.dump(req, f, indent=2)
        print("wrote", path)
