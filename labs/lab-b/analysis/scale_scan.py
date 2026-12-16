import json, math, sys
adir, root = sys.argv[1], sys.argv[2]
sys.path.insert(0, adir)
import lawlib as lw
base_K = lw.K
ids = ["2026-12-11/r1/lab-b/001","2026-12-11/r1/lab-b/002","2026-12-14/r2/lab-b/008","2026-12-10/r3/lab-b/001","2026-12-15/r3/lab-b/001",
       "2026-12-10/r2/lab-b/006","2026-12-10/r2/lab-b/007","2026-12-15/r3/lab-b/002","2026-12-10/r2/lab-b/011"]
ss = [0.96, 0.98, 0.99, 1.00, 1.01, 1.02, 1.04]
def mk(s):
    return lambda r, mode="flat": s * base_K(r, "flat")
for rid in ids:
    pos0, vel0, sp, dur, dt = lw.load_request(root + "/requests/" + rid + ".json")
    samples = json.load(open(root + "/results/" + rid + ".json"))["samples"]
    times = [s["t"] for s in samples]
    row = []
    for s in ss:
        lw.K = mk(s)
        pred = lw.simulate(pos0, vel0, sp, times, "flat", 0.002)
        se = 0; c = 0
        for smp, pp in zip(samples, pred):
            for obs in smp["particles"]:
                i = obs["id"]; se += (pp[i][0]-obs["pos"][0])**2 + (pp[i][1]-obs["pos"][1])**2; c += 2
        row.append((s, math.sqrt(se/c)/10))
    best = min(row, key=lambda x: x[1])
    print("%s %s best s=%.2f RMSE/L=%.4f | s=1.00: %.4f" % (rid, "".join(sp), best[0], best[1], [x for x in row if x[0]==1.0][0][1]))
    print("   " + "  ".join("s%.2f:%.4f" % x for x in row))
