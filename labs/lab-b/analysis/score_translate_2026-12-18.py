# Score 2026-12-18/r2/lab-b/001 (B-B translated dx -2) and control 2026-12-16/r3/lab-b/002 vs flat law at s=1.
import json, math, sys
adir, root = sys.argv[1], sys.argv[2]
sys.path.insert(0, adir)
import lawlib as lw
L = 10.0
def run(rid):
    pos0, vel0, sp, dur, dt = lw.load_request(root + "/requests/" + rid + ".json")
    samples = json.load(open(root + "/results/" + rid + ".json"))["samples"]
    times = [q["t"] for q in samples]
    pred = lw.simulate(pos0, vel0, sp, times, "flat", 0.002)
    out = []
    for k, s in enumerate(samples):
        e2 = 0.0
        for obs in s["particles"]:
            i = obs["id"]
            e2 += (pred[k][i][0]-obs["pos"][0])**2 + (pred[k][i][1]-obs["pos"][1])**2
        out.append((times[k], math.sqrt(e2/len(s["particles"]))/L))
    return out, pos0, vel0
for rid in ["2026-12-18/r2/lab-b/001", "2026-12-16/r3/lab-b/002"]:
    prof, pos0, vel0 = run(rid)
    rmse_all = math.sqrt(sum(e*e for _, e in prof)/len(prof))
    marks = [0.5, 3, 6, 12, 18, 24, 30]
    row = []
    for m in marks:
        best = min(prof, key=lambda x: abs(x[0]-m))
        row.append("t=%.1f:%.4f" % best)
    print(rid, "RMS-over-time %.4f" % rmse_all, " ".join(row))
    print("  start pos", pos0, "vel", vel0)
    print("  final-sample error %.4f" % prof[-1][1])
