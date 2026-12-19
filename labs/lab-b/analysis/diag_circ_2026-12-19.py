# Diagnose wall-free circular orbits: measured separation, centre drift, and phase vs flat-law prediction.
# Usage: python3 -I diag_circ_2026-12-19.py <repo_root> <request_id>
import sys, json, math
root, rid = sys.argv[1], sys.argv[2]
sys.path.insert(0, root + "/labs/lab-b/analysis")
import lawlib as lw
req = root + "/requests/" + rid + ".json"
res = json.load(open(root + "/results/" + rid + ".json"))
pos0, vel0, sp, dur, dt = lw.load_request(req)
samples = res["samples"]
times = [s["t"] for s in samples]
pred = lw.simulate(pos0, vel0, sp, times, "flat")
print(rid)
print(" t    sep_meas  sep_pred  centre_dx  centre_dy  phase_dev(rad)")
for k in range(0, len(samples), 75):  # every 1.5 time units
    s = samples[k]; p = s["particles"]; q = pred[k]
    sm = math.dist(p[0]["pos"], p[1]["pos"]); sp_ = math.dist(q[0], q[1])
    cm = [(p[0]["pos"][d] + p[1]["pos"][d]) / 2 for d in range(2)]
    cp = [(q[0][d] + q[1][d]) / 2 for d in range(2)]
    am = math.atan2(p[1]["pos"][1] - p[0]["pos"][1], p[1]["pos"][0] - p[0]["pos"][0])
    ap = math.atan2(q[1][1] - q[0][1], q[1][0] - q[0][0])
    dev = math.atan2(math.sin(am - ap), math.cos(am - ap))
    print("%5.2f  %8.3f  %8.3f  %9.3f  %9.3f  %8.3f" % (s["t"], sm, sp_, cm[0] - cp[0], cm[1] - cp[1], dev))
