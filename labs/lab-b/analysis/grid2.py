import json, math, sys
adir, root = sys.argv[1], sys.argv[2]
sys.path.insert(0, adir)
import lawlib as lw
base_K = lw.K
ids = ["2026-12-11/r1/lab-b/001","2026-12-11/r1/lab-b/002","2026-12-14/r2/lab-b/008","2026-12-10/r3/lab-b/001","2026-12-15/r3/lab-b/001"]
data = []
for rid in ids:
    pos0, vel0, sp, dur, dt = lw.load_request(root + "/requests/" + rid + ".json")
    samples = json.load(open(root + "/results/" + rid + ".json"))["samples"]
    data.append((pos0, vel0, sp, [s["t"] for s in samples], samples))
def run(s, d):
    lw.K = (lambda r, mode="flat": s * base_K(r, "flat") * (r/6.0)**(-d))
    tot = 0; c = 0
    out = []
    for pos0, vel0, sp, times, samples in data_cur:
        pass
    return
res = []
for s in [0.985, 0.9875, 0.99, 0.9925, 0.995, 1.0]:
    for dl in [-0.03, -0.015, 0.0, 0.015, 0.03]:
        lw.K = (lambda r, mode="flat", s=s, dl=dl: s * base_K(r, "flat") * (r/6.0)**(-dl))
        pooled = 0; per = []
        for pos0, vel0, sp, times, samples in data:
            pred = lw.simulate(pos0, vel0, sp, times, "flat", 0.002)
            se = 0; c = 0
            for smp, pp in zip(samples, pred):
                for obs in smp["particles"]:
                    i = obs["id"]; se += (pp[i][0]-obs["pos"][0])**2 + (pp[i][1]-obs["pos"][1])**2; c += 2
            e = math.sqrt(se/c)/10
            pooled += e*e; per.append(e)
        res.append((math.sqrt(pooled/len(data)), s, dl, per))
res.sort()
for r in res[:8]:
    print("pooled %.4f  s=%.4f  dexp=%+.3f  per-run %s" % (r[0], r[1], r[2], ["%.4f" % x for x in r[3]]))
