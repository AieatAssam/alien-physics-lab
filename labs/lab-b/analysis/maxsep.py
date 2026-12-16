import json, math, sys, glob, os
adir, root = sys.argv[1], sys.argv[2]
sys.path.insert(0, adir)
import lawlib as lw
ids = ["2026-12-10/r3/lab-b/001","2026-12-11/r1/lab-b/001","2026-12-11/r1/lab-b/002","2026-12-14/r2/lab-b/008","2026-12-15/r3/lab-b/001","2026-12-15/r3/lab-b/002","2026-12-10/r2/lab-b/006","2026-12-10/r2/lab-b/009","2026-12-10/r2/lab-b/010","2026-12-14/r2/lab-b/005","2026-12-10/r2/lab-b/001","2026-12-11/r1/lab-b/005","2026-12-11/r1/lab-b/013"]
for rid in ids:
    pos0, vel0, sp, dur, dt = lw.load_request(root + "/requests/" + rid + ".json")
    samples = json.load(open(root + "/results/" + rid + ".json"))["samples"]
    times = [s["t"] for s in samples]
    pred = lw.simulate(pos0, vel0, sp, times, "flat", 0.002)
    mx = 0; mn = 99; tmx = 0; ms_pred_max = 0
    e_by_t = []
    for s, pp in zip(samples, pred):
        ps = s["particles"]
        d = math.dist(ps[0]["pos"], ps[1]["pos"]); dp = math.dist(pp[0], pp[1])
        if d > mx: mx, tmx = d, s["t"]
        mn = min(mn, d); ms_pred_max = max(ms_pred_max, dp)
        e_by_t.append((s["t"], d))
    # error at t = 10, 20, 30
    errs = {}
    for s, pp in zip(samples, pred):
        for tt in (5.0, 10.0, 20.0, 30.0):
            if abs(s["t"] - tt) < 1e-6:
                e = math.sqrt(sum((pp[i][0]-s["particles"][i]["pos"][0])**2+(pp[i][1]-s["particles"][i]["pos"][1])**2 for i in range(2))/4)/10
                errs[tt] = round(e,4)
    print("%s %s T=%.0f  sep range [%.2f, %.2f] (max at t%.1f)  err@t5/10/20/30=%s" % (rid, "".join(p["species"] for p in [{"species":x} for x in sp]), dur, mn, mx, tmx, errs))
