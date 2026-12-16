import json, math, sys, glob, os
adir, root = sys.argv[1], sys.argv[2]
sys.path.insert(0, adir)
import lawlib as lw
rows = []
for rq in sorted(glob.glob(root + "/requests/*/r*/lab-b/*.json")):
    d = json.load(open(rq))
    dur = d["setup"]["duration"]
    if dur < 10 or len(d["setup"]["particles"]) < 2: continue
    rid = d["request_id"]
    rs = root + "/results/" + rid + ".json"
    if not os.path.exists(rs): continue
    res = json.load(open(rs))
    if not res.get("samples"): continue
    rows.append((rid, dur, d))
print("long lab-b runs with results:", len(rows))
for rid, dur, d in rows:
    pos0, vel0, sp, dd, dt = lw.load_request(root + "/requests/" + rid + ".json")
    samples = json.load(open(root + "/results/" + rid + ".json"))["samples"]
    times = [s["t"] for s in samples]
    pred = lw.simulate(pos0, vel0, sp, times, "flat", 0.002)
    se = 0; c = 0; worst = (0, 0)
    ms = float("inf"); tms = None
    errs = []
    for s, pp in zip(samples, pred):
        e2 = 0
        for obs in s["particles"]:
            i = obs["id"]
            e2 += (pp[i][0]-obs["pos"][0])**2 + (pp[i][1]-obs["pos"][1])**2
        se += e2; c += 2*len(s["particles"])
        errs.append((s["t"], math.sqrt(e2/(2*len(s["particles"])))/10))
        ps = s["particles"]
        for a in range(len(ps)):
            for b in range(a+1, len(ps)):
                dist = math.dist(ps[a]["pos"], ps[b]["pos"])
                if dist < ms: ms, tms = dist, s["t"]
    rmse = math.sqrt(se/c)/10
    mxe = max(errs, key=lambda x: x[1])
    print("%s %s n=%d T=%.1f RMSE/L=%.4f  minsep=%.2f@t%s  peak err %.4f@t%.2f" % (rid, "".join(p["species"] for p in d["setup"]["particles"]), len(pos0), dur, rmse, ms, str(tms), mxe[1], mxe[0]))
