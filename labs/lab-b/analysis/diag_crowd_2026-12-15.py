"""Diagnose 2026-12-15/r1/lab-b/004 and 005: initial velocities, min measured sep vs time, flat-law error per time.
Usage: python3 -I diag_crowd_2026-12-15.py <repo_root> <analysis_dir>
"""
import json, math, os, sys
root, adir = sys.argv[1], sys.argv[2]
sys.path.insert(0, adir)
import lawlib as lw
for nnn in ("004", "005"):
    rq = os.path.join(root, "requests/2026-12-15/r1/lab-b", nnn + ".json")
    rs = os.path.join(root, "results/2026-12-15/r1/lab-b", nnn + ".json")
    pos0, vel0, sp, dur, dt = lw.load_request(rq)
    print("== %s initial" % nnn)
    for i in range(len(sp)):
        print("  %d %s pos=(%.2f,%.2f) vel=(%.2f,%.2f)" % (i, sp[i], pos0[i][0], pos0[i][1], vel0[i][0], vel0[i][1]))
    samples = json.load(open(rs))["samples"]
    times = [s["t"] for s in samples]
    pred = lw.simulate(pos0, vel0, sp, times, "flat", 0.002)
    for k in range(0, len(samples), max(1, len(samples)//14)):
        s = samples[k]; ps = s["particles"]
        mind = min(math.dist(ps[a]["pos"], ps[b]["pos"]) for a in range(len(ps)) for b in range(a+1, len(ps)))
        e2 = sum((pred[k][o["id"]][0]-o["pos"][0])**2 + (pred[k][o["id"]][1]-o["pos"][1])**2 for o in ps)
        print("  t=%5.2f min_sep_meas=%.3f flat_RMSE/L=%.4f" % (s["t"], mind, math.sqrt(e2/(2*len(ps)))/10))
