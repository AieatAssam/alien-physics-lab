"""Extended core-exponent scan for 2026-12-15/r1/lab-b/001 (C-C), 002 (A-A), 003 (A-B), tracker, T3.
Usage: python3 -I scan_wide_p_2026-12-15.py <repo_root> <analysis_dir>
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
ps = [0.0, 0.10, 0.20, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.70, 0.80]
for nnn in ("001", "002", "003"):
    rq = os.path.join(root, "requests/2026-12-15/r1/lab-b", nnn + ".json")
    rs = os.path.join(root, "results/2026-12-15/r1/lab-b", nnn + ".json")
    pos0, vel0, sp, dur, dt = lw.load_request(rq)
    samples = json.load(open(rs))["samples"]
    times = [s["t"] for s in samples]
    row = []
    for p in ps:
        lw.K = make_K(p) if p > 0 else base_K
        pred = lw.simulate(pos0, vel0, sp, times, "flat", 0.002)
        se, n = 0.0, 0
        for s, pp in zip(samples, pred):
            for obs in s["particles"]:
                i = obs["id"]
                se += (pp[i][0] - obs["pos"][0]) ** 2 + (pp[i][1] - obs["pos"][1]) ** 2
                n += 2
        row.append((p, math.sqrt(se / n) / 10.0))
    best = min(row, key=lambda x: x[1])
    print("r1/%s %s  best p=%.2f RMSE/L=%.4f" % (nnn, "".join(sp), best[0], best[1]))
    print("   " + "  ".join("p%.2f:%.4f" % x for x in row))
