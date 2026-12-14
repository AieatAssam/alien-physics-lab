"""Scan one overall coefficient c for same-species pairs (A-A or C-C, equal mass, a_i = c K/r^2.5 u) and report
the RMSE/L at t<=3 and at full duration for each run. Diagnostic only; c is not a claim. Usage: python3 -I <root> <rid>..."""
import importlib.util, json, math, os, sys
ROOT, RIDS = sys.argv[1], sys.argv[2:]
d = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("uam", os.path.join(ROOT, "labs/lab-vernier/analysis/unified_AC_model_2026-12-13.py"))
uam = importlib.util.module_from_spec(spec); spec.loader.exec_module(uam)
def run(setup, times, c):
    pos = [list(p["pos"]) for p in setup["particles"]]; vel = [list(p["vel"]) for p in setup["particles"]]
    sp = [p["species"] for p in setup["particles"]]
    out, t = {}, 0.0
    uam.C_A, uam.C_C = c, c  # same-species: both particles use c
    for tt in times:
        while t + 1e-12 < tt:
            h = min(uam.H, tt - t); pos, vel = uam._step(pos, vel, sp, h); t += h
        out[round(tt, 9)] = [list(p) for p in pos]
    return out
for rid in RIDS:
    parts = rid.split("/")
    rq = os.path.join(ROOT, "requests", parts[0], parts[1], "lab-vernier", parts[3] + ".json")
    req = json.load(open(rq)); res = json.load(open(rq.replace("requests", "results")))
    times = [round(s["t"], 9) for s in res["samples"]]
    best = None
    line = []
    for c in [0.3 + 0.05 * k for k in range(0, 31)]:
        traj = run(req["setup"], times, c)
        e = {3: [0.0, 0], 1e9: [0.0, 0]}
        for s in res["samples"]:
            t = round(s["t"], 9); obs = {q["id"]: q["pos"] for q in s["particles"]}
            for lim in e:
                if t <= lim + 1e-9:
                    for i in range(len(obs)):
                        e[lim][0] += sum((traj[t][i][k] - obs[i][k]) ** 2 for k in range(2)); e[lim][1] += 2
        r3 = math.sqrt(e[3][0] / e[3][1]) / 10; rf = math.sqrt(e[1e9][0] / e[1e9][1]) / 10
        line.append((c, r3, rf))
    b3 = min(line, key=lambda x: x[1]); bf = min(line, key=lambda x: x[2])
    print(rid, "".join(p["species"] for p in req["setup"]["particles"]), "T", req["setup"]["duration"],
          "best c(t<=3)=%.2f err %.4f | best c(full)=%.2f err %.4f | c=1.00 t<=3 %.4f full %.4f" % (
          b3[0], b3[1], bf[0], bf[2] if False else bf[2], [x for x in line if abs(x[0]-1.0)<1e-9][0][1], [x for x in line if abs(x[0]-1.0)<1e-9][0][2]))
