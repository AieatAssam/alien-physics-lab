# Compare measured vs flat-law predicted separation for 2026-12-22/r2/lab-b/001.
# Usage: python3 -I sep_compare_2026-12-22.py <repo_root>
import sys, json, math
root = sys.argv[1]
sys.path.insert(0, root + "/labs/lab-b/analysis")
import lawlib as lw
rq = root + "/requests/2026-12-22/r2/lab-b/001.json"
rs = root + "/results/2026-12-22/r2/lab-b/001.json"
pos0, vel0, sp, dur, dt = lw.load_request(rq)
res = json.load(open(rs))
samples = res["samples"]
times = [s["t"] for s in samples]
pred = lw.simulate(pos0, vel0, sp, times)
for k, (s, pp) in enumerate(zip(samples, pred)):
    if k % 15 != 0 and k != len(samples) - 1:
        continue
    m = s["particles"]
    ms = math.dist(m[0]["pos"], m[1]["pos"])
    ps = math.dist(pp[0], pp[1])
    print("t=%.2f meas_sep=%.3f pred_sep=%.3f" % (s["t"], ms, ps))
