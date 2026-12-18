# Scores round-3 (2026-12-16) lab-b runs 001-003 at the pre-registered coupling scales.
import json, math, sys
adir, root = sys.argv[1], sys.argv[2]
sys.path.insert(0, adir)
import lawlib as lw
base_K = lw.K
cases = [("2026-12-16/r3/lab-b/001", [0.9925, 1.0]),
         ("2026-12-16/r3/lab-b/002", [1.0, 0.9925]),
         ("2026-12-16/r3/lab-b/003", [0.995, 1.0])]
for rid, scales in cases:
    pos0, vel0, sp, dur, dt = lw.load_request(root + "/requests/" + rid + ".json")
    samples = json.load(open(root + "/results/" + rid + ".json"))["samples"]
    times = [s["t"] for s in samples]
    out = []
    for s in scales:
        lw.K = (lambda sc: (lambda r, mode="flat": sc * base_K(r, "flat")))(s)
        pred = lw.simulate(pos0, vel0, sp, times, "flat", 0.002)
        se = 0.0; c = 0
        for smp, pp in zip(samples, pred):
            for obs in smp["particles"]:
                i = obs["id"]
                se += (pp[i][0]-obs["pos"][0])**2 + (pp[i][1]-obs["pos"][1])**2; c += 2
        out.append("s=%.4f RMSE/L=%.4f" % (s, math.sqrt(se/c)/10))
    print(rid, "".join(sp), " | ".join(out), flush=True)
