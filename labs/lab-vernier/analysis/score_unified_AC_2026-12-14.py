"""Score the unified A-C law (labs/lab-vernier/analysis/unified_AC_model_2026-12-13.py, frozen 2026-12-13) on every
lab-vernier two-particle A-C run in the repo, flagged in-fit vs out-of-sample by request id list below.
Error = RMSE over (sample, particle, coord) / L, reported at t <= 5 and full duration.
Usage: python3 -I score_unified_AC_2026-12-14.py <repo root>
"""
import glob, importlib.util, json, math, os, sys
ROOT = sys.argv[1]
spec = importlib.util.spec_from_file_location("uam", os.path.join(ROOT, "labs/lab-vernier/analysis/unified_AC_model_2026-12-13.py"))
uam = importlib.util.module_from_spec(spec); spec.loader.exec_module(uam)

def simulate(setup, t_obs):
    pos = [list(p["pos"]) for p in setup["particles"]]
    vel = [list(p["vel"]) for p in setup["particles"]]
    sp = [p["species"] for p in setup["particles"]]
    out, t = {}, 0.0
    for tt in t_obs:
        while t + 1e-12 < tt:
            h = min(uam.H, tt - t)
            pos, vel = uam._step(pos, vel, sp, h)
            t += h
        out[round(tt, 9)] = [list(p) for p in pos]
    return out

rows = []
for rq in sorted(glob.glob(os.path.join(ROOT, "requests", "*", "*", "lab-vernier", "*.json"))):
    req = json.load(open(rq))
    ps = req["setup"]["particles"]
    if len(ps) != 2 or sorted(p["species"] for p in ps) != ["A", "C"]:
        continue
    r0 = math.dist(ps[0]["pos"], ps[1]["pos"])
    if not (1.5 - 1e-9 <= r0 <= 7.0 + 1e-9):
        continue
    res_p = rq.replace(os.path.join(ROOT, "requests"), os.path.join(ROOT, "results"))
    if not os.path.exists(res_p):
        continue
    res = json.load(open(res_p))
    if res.get("status") != "ok" or not res.get("samples"):
        continue
    # keep species order as given; the unified model uses species[0], species[1] directly
    setup = req["setup"]
    traj = simulate(setup, [round(s["t"], 9) for s in res["samples"]])
    e2 = {5: [0, 0], 1e9: [0, 0]}
    for s in res["samples"]:
        t = round(s["t"], 9)
        obs = {q["id"]: q["pos"] for q in s["particles"]}
        if 0 not in obs or 1 not in obs:
            continue
        for lim in e2:
            if t <= lim + 1e-9:
                for i in range(2):
                    e2[lim][0] += (traj[t][i][0] - obs[i][0]) ** 2 + (traj[t][i][1] - obs[i][1]) ** 2
                    e2[lim][1] += 2
    rows.append((req["request_id"], "".join(p["species"] for p in ps), r0, setup["duration"],
                 math.sqrt(e2[5][0] / e2[5][1]) / 10.0, math.sqrt(e2[1e9][0] / e2[1e9][1]) / 10.0,
                 req["account"]))
print("%-27s %-4s %6s %5s %-8s %8s %8s" % ("request", "sp", "r0", "T", "account", "t<=5", "full"))
for r in rows:
    print("%-27s %-4s %6.2f %5.1f %-8s %8.4f %8.4f" % (r[0], r[1], r[2], r[3], r[6], r[4], r[5]))
