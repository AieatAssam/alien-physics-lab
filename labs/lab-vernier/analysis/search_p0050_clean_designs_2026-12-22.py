"""Random search for in-domain P-0050 designs that the paper model keeps apart (min pair > 3.0). Read-only.
Run: python3 -I search_p0050_clean_designs_2026-12-22.py <repo_root> <seed> <N> <trials> <T>. Used to pick review runs 001-005."""
import importlib.util, math, os, sys, random, json
REPO = sys.argv[1]
spec = importlib.util.spec_from_file_location("p50", os.path.join(REPO, "papers/P-0050/model.py"))
p50 = importlib.util.module_from_spec(spec); spec.loader.exec_module(p50)
rng = random.Random(int(sys.argv[2]))
N = int(sys.argv[3]); trials = int(sys.argv[4]); T = float(sys.argv[5])
def place(n):
    for _ in range(20000):
        pts = []
        while len(pts) < n:
            p = [rng.uniform(1.0, 9.0), rng.uniform(1.0, 9.0)]
            if all(5.0 <= math.dist(p, q) <= 9.0 for q in pts):
                pts.append(p)
            else:
                break
        if len(pts) == n:
            # check all pairs in [5,9]
            if all(5.0 <= math.dist(pts[i], pts[j]) <= 9.0 for i in range(n) for j in range(i+1, n)):
                return pts
    return None
out = []
for t in range(trials):
    pts = place(N)
    if pts is None: continue
    parts = [{"species": rng.choice("ABC"), "pos": [round(x,3) for x in p],
              "vel": [round(rng.uniform(-0.15,0.15),3), round(rng.uniform(-0.15,0.15),3)]} for p in pts]
    setup = {"particles": parts, "duration": T, "sample_dt": round(T/2000, 9)}
    samp = p50.predict(setup)
    m = 1e9
    for s in samp:
        ps = [q["pos"] for q in s["particles"]]
        for i in range(N):
            for j in range(i+1, N):
                m = min(m, math.dist(ps[i], ps[j]))
    out.append((m, setup))
    if m > 3.0:
        print("KEEP", round(m,3), "".join(p["species"] for p in parts), json.dumps(setup), flush=True)
print("done", len(out), "best", max((o[0] for o in out), default=None), flush=True)
