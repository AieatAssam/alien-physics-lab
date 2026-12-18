# Error versus time for round-3 runs 001-003 at the predicted scale, to see whether misfit is early or late.
import json, math, sys
adir, root = sys.argv[1], sys.argv[2]
sys.path.insert(0, adir)
import lawlib as lw
base_K = lw.K
cases = [("2026-12-16/r3/lab-b/002", 1.0), ("2026-12-16/r3/lab-b/001", 0.9925), ("2026-12-16/r3/lab-b/003", 0.995)]
for rid, s in cases:
    pos0, vel0, sp, dur, dt = lw.load_request(root + "/requests/" + rid + ".json")
    samples = json.load(open(root + "/results/" + rid + ".json"))["samples"]
    times = [q["t"] for q in samples]
    lw.K = (lambda sc: (lambda r, mode="flat": sc * base_K(r, "flat")))(s)
    pred = lw.simulate(pos0, vel0, sp, times, "flat", 0.002)
    row = []
    for k in [25, 75, 150, 300, 600, 900, 1200, 1499]:
        if k >= len(samples): continue
        e = 0.0
        for obs in samples[k]["particles"]:
            i = obs["id"]
            e += (pred[k][i][0]-obs["pos"][0])**2 + (pred[k][i][1]-obs["pos"][1])**2
        row.append("t=%.1f:%.3f" % (times[k], math.sqrt(e/2)/10))
    print(rid, s, " ".join(row), flush=True)
