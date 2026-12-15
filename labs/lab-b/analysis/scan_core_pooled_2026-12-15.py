"""Scan core exponent p over the three A-B graze runs (2026-12-14 r1/001, r2/001, r3/002).
Usage: python3 -I scan_core_pooled_2026-12-15.py <repo_root> <analysis_dir>
"""
import json, math, os, sys
root, adir = sys.argv[1], sys.argv[2]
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
runs = [("r1", "001"), ("r2", "001"), ("r3", "002")]
ps = [0.0] + [round(0.30 + 0.05 * i, 2) for i in range(9)]  # 0.30..0.70
table = {}
for rnd, nnn in runs:
    rq = os.path.join(root, "requests/2026-12-14", rnd, "lab-b", nnn + ".json")
    rs = os.path.join(root, "results/2026-12-14", rnd, "lab-b", nnn + ".json")
    pos0, vel0, sp, dur, dt = lw.load_request(rq)
    samples = json.load(open(rs))["samples"]
    times = [s["t"] for s in samples]
    for p in ps:
        lw.K = make_K(p) if p > 0 else base_K
        pred = lw.simulate(pos0, vel0, sp, times, "flat", 0.002)
        se, n = 0.0, 0
        for s, pp in zip(samples, pred):
            for obs in s["particles"]:
                i = obs["id"]
                se += (pp[i][0] - obs["pos"][0]) ** 2 + (pp[i][1] - obs["pos"][1]) ** 2
                n += 2
        table.setdefault(p, {})[rnd + "/" + nnn] = math.sqrt(se / n) / 10.0
print("p      " + "  ".join("%s/%s" % k for k in runs) + "   mean")
best = None
for p in ps:
    v = [table[p][r + "/" + n] for r, n in runs]
    m = sum(v) / len(v)
    print("%-5.2f  " % p + "  ".join("%.4f" % x for x in v) + "   %.4f" % m)
    if p > 0 and (best is None or m < best[1]):
        best = (p, m)
print("best core p (mean RMSE/L over 3 graze runs): %.2f  mean %.4f" % best)
