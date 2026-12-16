import json, math, sys
adir, root = sys.argv[1], sys.argv[2]
sys.path.insert(0, adir)
import lawlib as lw
base_K = lw.K
groups = {
 "AA": ["2026-12-11/r1/lab-b/001","2026-12-11/r1/lab-b/002","2026-12-14/r2/lab-b/008","2026-12-10/r3/lab-b/001","2026-12-15/r3/lab-b/001"],
 "BB": ["2026-12-10/r2/lab-b/006","2026-12-10/r2/lab-b/007","2026-12-15/r3/lab-b/002","2026-12-10/r2/lab-b/011"],
 "AB": ["2026-12-10/r2/lab-b/002","2026-12-10/r3/lab-b/003","2026-12-11/r1/lab-b/006","2026-12-10/r2/lab-b/001"],
 "AC": ["2026-12-14/r2/lab-b/005","2026-12-10/r3/lab-b/005","2026-12-11/r1/lab-b/012","2026-12-15/r3/lab-b/003"],
}
ss = [0.975 + 0.0025*i for i in range(0, 13)]  # 0.975..1.005
def mk(s): return lambda r, mode="flat": s * base_K(r, "flat")
for g, ids in groups.items():
    tot = {s: 0.0 for s in ss}
    rows = []
    for rid in ids:
        pos0, vel0, sp, dur, dt = lw.load_request(root + "/requests/" + rid + ".json")
        samples = json.load(open(root + "/results/" + rid + ".json"))["samples"]
        times = [s["t"] for s in samples]
        best = None
        for s in ss:
            lw.K = mk(s)
            pred = lw.simulate(pos0, vel0, sp, times, "flat", 0.002)
            se = 0; c = 0
            for smp, pp in zip(samples, pred):
                for obs in smp["particles"]:
                    i = obs["id"]; se += (pp[i][0]-obs["pos"][0])**2 + (pp[i][1]-obs["pos"][1])**2; c += 2
            e = math.sqrt(se/c)/10
            if best is None or e < best[1]: best = (s, e)
            tot[s] += e*e
        rows.append((rid, best))
    bestTot = min(tot, key=lambda s: tot[s])
    print("== group %s: best common s=%.4f (pooled RMSE/L %.4f); s=1.000 pooled %.4f" % (g, bestTot, math.sqrt(tot[bestTot]/len(ids)), math.sqrt(tot[1.0]/len(ids)) if 1.0 in tot else float('nan')))
    for rid, b in rows: print("   %s  best s=%.4f RMSE/L=%.4f" % (rid, b[0], b[1]))
