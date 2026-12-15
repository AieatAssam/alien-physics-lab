"""Score 2026-12-15/r1/lab-b/001..005 with the P-0037 flat law plus a core p in {0, 0.40, 0.45, 0.50}.
Usage: python3 -I score_r1_2026-12-15.py <repo_root> <analysis_dir>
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
ids = ["001", "002", "003", "004", "005"]
ps = [0.0, 0.35, 0.40, 0.45, 0.50, 0.55]
for nnn in ids:
    rq = os.path.join(root, "requests/2026-12-15/r1/lab-b", nnn + ".json")
    rs = os.path.join(root, "results/2026-12-15/r1/lab-b", nnn + ".json")
    pos0, vel0, sp, dur, dt = lw.load_request(rq)
    samples = json.load(open(rs))["samples"]
    times = [s["t"] for s in samples]
    mind = min(min(math.dist(ps_[a]["pos"], ps_[b]["pos"]) for a in range(len(ps_)) for b in range(a+1, len(ps_)))
               if len(ps_) > 1 else 99 for ps_ in [s["particles"] for s in samples])
    print("== r1/%s  n=%d species=%s dur=%s dt=%s  samples=%d  min meas sep=%.3f" %
          (nnn, len(sp), "".join(sp), dur, dt, len(samples), mind))
    out = {}
    for p in ps:
        lw.K = make_K(p) if p > 0 else base_K
        pred = lw.simulate(pos0, vel0, sp, times, "flat", 0.002)
        se, n = 0.0, 0
        per_t = []
        for s, pp in zip(samples, pred):
            e2 = 0.0
            for obs in s["particles"]:
                i = obs["id"]
                d2 = (pp[i][0] - obs["pos"][0]) ** 2 + (pp[i][1] - obs["pos"][1]) ** 2
                se += d2; e2 += d2; n += 2
            per_t.append((s["t"], math.sqrt(e2 / (2 * len(s["particles"]))) / 10.0))
        out[p] = (math.sqrt(se / n) / 10.0, per_t)
        print("  p=%.2f RMSE/L=%.4f" % (p, out[p][0]))
    if nnn in ("004", "005"):
        best = min(ps[1:], key=lambda q: out[q][0])
        print("  best p=%.2f; per-t RMSE/L (p=best):" % best)
        for t, e in out[best][1][::max(1, len(out[best][1]) // 12)]:
            print("    t=%.2f  %.4f" % (t, e))
