"""Score one A-B graze request id against core exponents p in {0 (flat), 0.40, 0.45, 0.50} with lawlib.
Usage: python3 -I score_core_by_id_2026-12-14.py <repo_root> <analysis_dir> <nnn> <round>
  e.g. ... <repo_root> <analysis_dir> 002 r3   (reads requests/2026-12-14/r3/lab-b/002.json, results/... )
Pre-registration: out/labs/lab-b/analysis/prereg_core_r3_2026-12-14.json.
"""
import json, math, os, sys
root, adir, nnn, rnd = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
sys.path.insert(0, adir)
import lawlib as lw
base_K = lw.K
K25 = lw.K_NODES[0]
def make_K(p):
    def K(r, mode="flat"):
        if r < 2.5:
            return K25 * (r / 2.5) ** p
        return base_K(r, "flat")
    return K
rq = os.path.join(root, "requests/2026-12-14", rnd, "lab-b", nnn + ".json")
rs = os.path.join(root, "results/2026-12-14", rnd, "lab-b", nnn + ".json")
pos0, vel0, sp, dur, dt = lw.load_request(rq)
samples = json.load(open(rs))["samples"]
times = [s["t"] for s in samples]
for p in (0.0, 0.40, 0.45, 0.50):
    lw.K = make_K(p) if p > 0 else base_K
    pred = lw.simulate(pos0, vel0, sp, times, "flat", 0.002)
    se, n = 0.0, 0
    for s, pp in zip(samples, pred):
        for obs in s["particles"]:
            i = obs["id"]
            se += (pp[i][0] - obs["pos"][0]) ** 2 + (pp[i][1] - obs["pos"][1]) ** 2
            n += 2
    print("p=%.2f  RMSE/L=%.4f" % (p, math.sqrt(se / n) / 10.0))
mind = min(math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"]) for s in samples)
print("measured min sep %.3f" % mind)
