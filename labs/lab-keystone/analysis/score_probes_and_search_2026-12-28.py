import importlib.util, json, math, random, sys
REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p55", REPO + "/papers/P-0055/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

def minsep(samples):
    best = (1e9, None)
    for s in samples:
        p = s["particles"]
        for i in range(len(p)):
            for j in range(i+1, len(p)):
                d = math.dist(p[i]["pos"], p[j]["pos"])
                if d < best[0]: best = (d, s["t"])
    return best

def score_probe(rid):
    d = json.load(open(f"{REPO}/results/2026-12-27/r3/lab-keystone/{rid}.json"))
    setup = json.load(open(f"{REPO}/requests/2026-12-27/r3/lab-keystone/{rid}.json"))["setup"]
    pred = m.predict(setup)
    errs = []
    for a, b in zip(pred, d["samples"]):
        se = sum(((pa["pos"][0]-pb["pos"][0])**2 + (pa["pos"][1]-pb["pos"][1])**2) for pa, pb in zip(a["particles"], b["particles"]))
        errs.append(se / len(a["particles"]))
    rmse = math.sqrt(sum(errs)/len(errs)) / 10.0
    return rmse

if __name__ == "__main__" and "probe" in sys.argv:
    for r in ["001", "002"]:
        print("probe", r, "RMSE/L full", round(score_probe(r), 4))

def cand_ok(parts):
    n = len(parts)
    for i in range(n):
        for j in range(i+1, n):
            r = math.dist(parts[i]["pos"], parts[j]["pos"])
            if not (3.5 <= r <= 9.0): return False
    return True

def make(rng):
    # 4 particles, random positions in the chamber, pairwise sep in [3.5, 9]
    for _ in range(2000):
        sp = [rng.choice("ABC") for _ in range(4)]
        pos = [[rng.uniform(1, 9), rng.uniform(1, 9)] for _ in range(4)]
        vel = [[rng.uniform(-0.6, 0.6), rng.uniform(-0.6, 0.6)] for _ in range(4)]
        parts = [{"species": s, "pos": [round(p[0], 3), round(p[1], 3)], "vel": [round(v[0], 3), round(v[1], 3)]} for s, p, v in zip(sp, pos, vel)]
        if cand_ok(parts) and len(set(sp)) >= 2:
            return parts
    return None

if __name__ == "__main__" and "search" in sys.argv:
    rng = random.Random(20261228)
    best = []
    for k in range(400):
        parts = make(rng)
        if parts is None: continue
        setup = {"particles": parts, "duration": 30.0, "sample_dt": 0.1}
        try:
            samples = m.predict(setup)
        except ValueError as e:
            continue
        ms, tm = minsep(samples)
        # require a mixed set with at least one attractive pair and one repulsive pair
        sps = [p["species"] for p in parts]
        Q = {"A": 1.0, "B": 0.5, "C": -0.5}
        signs = {Q[sps[i]]*Q[sps[j]] > 0 for i in range(4) for j in range(i+1,4) if Q[sps[i]]*Q[sps[j]] != 0}
        if signs != {True, False}: continue
        best.append((ms, tm, parts))
    best.sort(key=lambda x: -x[0])
    for ms, tm, parts in best[:5]:
        print(round(ms,3), round(tm,2), json.dumps(parts))
