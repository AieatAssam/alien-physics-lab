"""Score P-0050 predict() on pre-registered held-out runs (2026-12-20/r3/lab-keystone 001-011).
Usage: python3 -I score_heldout_P0050_2026-12-21.py <repo_root>
Error = RMSE over (sample, particle, coord) divided by L=10, using the request setup for predict()
and the tracker samples as truth. Also reports the measured minimum pair separation over the run.
"""
import hashlib, importlib.util, json, math, os, sys

root = sys.argv[1]
mpath = os.path.join(root, "papers", "P-0050", "model.py")
sha = hashlib.sha256(open(mpath, "rb").read()).hexdigest()
print("model sha256", sha)
spec = importlib.util.spec_from_file_location("p0050", mpath)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

L = 10.0
rows = []
for i in range(1, 12):
    rid = "2026-12-20/r3/lab-keystone/%03d" % i
    req = json.load(open(os.path.join(root, "requests", rid[:10], "r3", "lab-keystone", "%03d.json" % i)))
    res = json.load(open(os.path.join(root, "results", rid[:10], "r3", "lab-keystone", "%03d.json" % i)))
    setup = req["setup"]
    pred = mod.predict(setup)
    se, n = 0.0, 0
    min_sep = float("inf")
    for ps, pm in zip(pred, res["samples"]):
        assert abs(ps["t"] - pm["t"]) < 1e-6
        P = ps["particles"]
        M = pm["particles"]
        for a, b in zip(P, M):
            for k in range(2):
                se += (a["pos"][k] - b["pos"][k]) ** 2
                n += 1
        for a in range(len(M)):
            for b in range(a + 1, len(M)):
                d = math.dist(M[a]["pos"], M[b]["pos"])
                min_sep = min(min_sep, d)
    rmse = math.sqrt(se / n) / L
    sp = "".join(p["species"] for p in setup["particles"])
    rows.append((rid[-3:], sp, len(setup["particles"]), rmse, min_sep, res.get("cost")))
    print("%s %-5s N=%d RMSE/L=%.4f measured_min_sep=%.2f cost=%s" % (rid[-3:], sp, len(setup["particles"]), rmse, min_sep, res.get("cost")))

above01 = sum(1 for r in rows if r[3] > 0.1)
above03 = sum(1 for r in rows if r[3] > 0.3)
print("runs above 0.1:", above01, " above 0.3:", above03)
print("PASS" if (above01 <= 3 and above03 == 0) else "FAIL (prereg criteria)")
