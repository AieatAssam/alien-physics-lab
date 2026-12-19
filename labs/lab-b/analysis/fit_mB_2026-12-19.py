# Test a single B-mass correction: multiply ALL accelerations of B particles by s (equivalent to m_B -> m_B / s).
# This changes B-B and A-B (B side) and B-C, and leaves A and C accelerations unchanged.
# Usage: python3 -I fit_mB_2026-12-19.py <repo_root> <rid> [<rid> ...]   (env SS=comma list of s)
import sys, json, math, os
root = sys.argv[1]
sys.path.insert(0, root + "/labs/lab-b/analysis")
import lawlib as lw
orig = lw.accel
S = {"s": 1.0}
def accel_s(pos, species, mode="flat", rfloor=0.3):
    a = orig(pos, species, mode, rfloor)
    if S["s"] != 1.0:
        for i, sp in enumerate(species):
            if sp == "B":
                a[i][0] *= S["s"]; a[i][1] *= S["s"]
    return a
lw.accel = accel_s
rids = sys.argv[2:]
data = {}
for rid in rids:
    req = root + "/requests/" + rid + ".json"
    res = json.load(open(root + "/results/" + rid + ".json"))
    data[rid] = (lw.load_request(req), res)
def rmse(rid, s):
    S["s"] = s
    (pos0, vel0, sp, dur, dt), res = data[rid]
    samples = res["samples"]
    pred = lw.simulate(pos0, vel0, sp, [q["t"] for q in samples], "flat")
    se = n = 0
    for q, pp in zip(samples, pred):
        for obs in q["particles"]:
            i = obs["id"]
            se += (pp[i][0]-obs["pos"][0])**2 + (pp[i][1]-obs["pos"][1])**2; n += 2
    return math.sqrt(se / n) / lw.L
SS = [float(x) for x in os.environ.get("SS", "1.0,1.01,1.015,1.02").split(",")]
for s in SS:
    print("s=%.3f " % s + " ".join("%s:%.4f" % (r, rmse(r, s)) for r in rids), flush=True)
