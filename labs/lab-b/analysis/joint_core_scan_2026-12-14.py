"""Joint scan of core exponent p over the two A-B graze runs (r1/001 T3, r2/001 T3).
Usage: python3 -I joint_core_scan_2026-12-14.py <repo_root> <analysis_dir>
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
runs = ["2026-12-14/r1/lab-b/001", "2026-12-14/r2/lab-b/001"]
data = []
for name in runs:
    rq = os.path.join(root, "requests", name + ".json")
    rs = os.path.join(root, "results", name + ".json")
    pos0, vel0, sp, dur, dt = lw.load_request(rq)
    res = json.load(open(rs))
    data.append((pos0, vel0, sp, res["samples"]))
print("p     " + "  ".join("RMSE/L(%s)" % r.split('/')[-2] for r in runs) + "   joint(mean)")
best = None
for k in range(0, 17):
    p = 0.05 * k
    lw.K = make_K(p)
    vals = []
    for pos0, vel0, sp, samples in data:
        times = [s["t"] for s in samples]
        pred = lw.simulate(pos0, vel0, sp, times, "flat", 0.002)
        se, n = 0.0, 0
        for s, pp in zip(samples, pred):
            for obs in s["particles"]:
                i = obs["id"]
                se += (pp[i][0] - obs["pos"][0]) ** 2 + (pp[i][1] - obs["pos"][1]) ** 2
                n += 2
        vals.append(math.sqrt(se / n) / 10.0)
    j = sum(vals) / len(vals)
    print("%.2f  " % p + "  ".join("%.4f" % v for v in vals) + "   %.4f" % j)
    if best is None or j < best[1]:
        best = (p, j)
print("best joint p = %.2f, mean RMSE/L = %.4f" % best)
