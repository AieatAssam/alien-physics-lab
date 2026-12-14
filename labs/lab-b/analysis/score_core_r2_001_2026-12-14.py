"""Out-of-sample core-exponent test on 2026-12-14/r2/lab-b/001 (A-B graze, offset 2.5, speed 0.8 each, T3).
K(r) = K(2.5) (r/2.5)^p below r = 2.5; piecewise table above. p scanned.
Usage: python3 -I score_core_r2_001_2026-12-14.py <repo_root> <analysis_dir>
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

req = json.load(open(os.path.join(root, "requests/2026-12-14/r2/lab-b/001.json")))
res = json.load(open(os.path.join(root, "results/2026-12-14/r2/lab-b/001.json")))
pos0, vel0, sp, dur, dt = lw.load_request(os.path.join(root, "requests/2026-12-14/r2/lab-b/001.json"))
samples = res["samples"]
times = [s["t"] for s in samples]
meas_sep = {round(s["t"], 6): math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"]) for s in samples}
mind = min(meas_sep.values())
print("measured: sep(t=1)=%.3f sep(t=2)=%.3f min sep=%.3f" % (meas_sep[1.0], meas_sep[2.0], mind))

for p in (0.0, 0.3, 0.4, 0.5, 1.0):
    lw.K = make_K(p)
    pred = lw.simulate(pos0, vel0, sp, times, "flat", 0.002)
    se, n = 0.0, 0
    for s, pp in zip(samples, pred):
        for obs in s["particles"]:
            i = obs["id"]
            se += (pp[i][0] - obs["pos"][0]) ** 2 + (pp[i][1] - obs["pos"][1]) ** 2
            n += 2
    rmse = math.sqrt(se / n) / 10.0
    sep2 = math.dist(pp[0], pp[1])
    print("p=%.1f  RMSE/L=%.4f  pred sep(t=3)=%.3f" % (p, rmse, sep2))
