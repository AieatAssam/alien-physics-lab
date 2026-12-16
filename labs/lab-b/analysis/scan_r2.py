import json, math, sys
adir, root = sys.argv[1], sys.argv[2]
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
ps = [0.0, 0.20, 0.30, 0.40, 0.45, 0.50, 0.55, 0.60, 0.70]
runs = [("2026-12-16/r2/lab-b/001", "AA off1.5"), ("2026-12-16/r2/lab-b/002", "CC off1.5"),
        ("2026-12-16/r2/lab-b/003", "CC off2.0 replicate"), ("2026-12-15/r1/lab-b/001", "CC off2.0 ref"),
        ("2026-12-15/r1/lab-b/002", "AA off2.0 ref"), ("2026-12-15/r1/lab-b/003", "AB off1.5 ref")]
for rid, name in runs:
    d, r, _, _, n = rid.split("/")[0], None, None, None, None
    rq = root + "/requests/" + rid.replace("lab-b/", "lab-b/") + ".json"
    rs = root + "/results/" + rid + ".json"
    pos0, vel0, sp, dur, dt = lw.load_request(rq)
    samples = json.load(open(rs))["samples"]
    times = [s["t"] for s in samples]
    row = []
    for p in ps:
        lw.K = make_K(p) if p > 0 else base_K
        pred = lw.simulate(pos0, vel0, sp, times, "flat", 0.002)
        se = 0.0; c = 0
        for s, pp in zip(samples, pred):
            for obs in s["particles"]:
                i = obs["id"]
                se += (pp[i][0]-obs["pos"][0])**2 + (pp[i][1]-obs["pos"][1])**2; c += 2
        row.append((p, math.sqrt(se/c)/10))
    best = min(row, key=lambda x: x[1])
    ms = min(math.dist(s["particles"][a]["pos"], s["particles"][b]["pos"]) for s in samples for a in range(len(s["particles"])) for b in range(a+1, len(s["particles"])))
    print("%s [%s] %s  best p=%.2f RMSE/L=%.4f  min meas sep=%.2f" % (rid, name, "".join(sp), best[0], best[1], ms))
    print("   " + "  ".join("p%.2f:%.4f" % x for x in row))
