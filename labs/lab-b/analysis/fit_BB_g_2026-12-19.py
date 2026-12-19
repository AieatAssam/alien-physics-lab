# Scan a multiplier g on the B-B pair force only (flat K law otherwise) against measured B-B runs.
# Usage: python3 -I fit_BB_g_2026-12-19.py <repo_root> <rid> [<rid> ...]
import sys, json, math
root = sys.argv[1]
sys.path.insert(0, root + "/labs/lab-b/analysis")
import lawlib as lw
orig = lw.accel
G = {"g": 1.0}
def accel_g(pos, species, mode="flat", rfloor=0.3):
    a = orig(pos, species, mode, rfloor)
    if G["g"] == 1.0:
        return a
    # extra (g-1) times the B-B pair force: recompute for B-B pairs only
    n = len(pos)
    for i in range(n):
        for j in range(i + 1, n):
            if species[i] == "B" and species[j] == "B":
                dx = pos[j][0] - pos[i][0]; dy = pos[j][1] - pos[i][1]
                r = math.hypot(dx, dy); rr = max(r, rfloor)
                f = (G["g"] - 1.0) * lw.Q["B"] ** 2 * lw.K(rr, mode) / rr ** lw.P
                ux, uy = dx / r, dy / r
                a[i][0] += f * ux / lw.M["B"]; a[i][1] += f * uy / lw.M["B"]
                a[j][0] -= f * ux / lw.M["B"]; a[j][1] -= f * uy / lw.M["B"]
    return a
lw.accel = accel_g
rids = sys.argv[2:]
data = {}
for rid in rids:
    req = root + "/requests/" + rid + ".json"
    res = json.load(open(root + "/results/" + rid + ".json"))
    data[rid] = (lw.load_request(req), res)
def rmse(rid, g):
    G["g"] = g
    (pos0, vel0, sp, dur, dt), res = data[rid]
    samples = res["samples"]
    pred = lw.simulate(pos0, vel0, sp, [s["t"] for s in samples], "flat")
    se = n = 0
    for s, pp in zip(samples, pred):
        for obs in s["particles"]:
            i = obs["id"]
            se += (pp[i][0]-obs["pos"][0])**2 + (pp[i][1]-obs["pos"][1])**2; n += 2
    return math.sqrt(se / n) / lw.L
for g in [float(x) for x in __import__("os").environ.get("GS","0.85,0.9,0.95,1.0,1.05,1.1,1.15,1.2,1.3").split(",")]:
    print("g=%.2f " % g + " ".join("%s:%.4f" % (r.split('/')[-1], rmse(r, g)) for r in rids), flush=True)
