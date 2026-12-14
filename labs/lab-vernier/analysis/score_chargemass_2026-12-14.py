"""Score charge_mass_model_2026-12-14.py on lab-vernier runs in the repo (all species, all particle counts).
Error = RMSE over (sample, particle, coordinate) / L, at t <= 3 and at the full duration. Prints one row per run.
Usage: python3 -I score_chargemass_2026-12-14.py <repo root> [round-path-substring]
"""
import glob, importlib.util, json, math, os, sys
ROOT = sys.argv[1]
FILTER = sys.argv[2] if len(sys.argv) > 2 else ""
spec = importlib.util.spec_from_file_location("cm", os.path.join(os.path.dirname(os.path.abspath(__file__)), "charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)

rows = []
for rq in sorted(glob.glob(os.path.join(ROOT, "requests", "*", "*", "lab-vernier", "*.json"))):
    rid = None
    req = json.load(open(rq))
    rid = req["request_id"]
    if FILTER and FILTER not in rid:
        continue
    rs = rq.replace(os.path.join(ROOT, "requests"), os.path.join(ROOT, "results"))
    if not os.path.exists(rs):
        continue
    res = json.load(open(rs))
    if res.get("status") != "ok" or not res.get("samples"):
        continue
    pred = {round(s["t"], 9): s["particles"] for s in cm.predict(req["setup"])}
    e2 = {3: [0.0, 0], 1e9: [0.0, 0]}
    for s in res["samples"]:
        t = round(s["t"], 9)
        if t not in pred:
            continue
        obs = {p["id"]: p["pos"] for p in s["particles"]}
        for lim in e2:
            if t <= lim + 1e-9:
                for p in pred[t]:
                    if p["id"] in obs:
                        e2[lim][0] += (p["pos"][0] - obs[p["id"]][0]) ** 2 + (p["pos"][1] - obs[p["id"]][1]) ** 2
                        e2[lim][1] += 2
    ps = req["setup"]["particles"]
    sep = min(math.dist(ps[i]["pos"], ps[j]["pos"]) for i in range(len(ps)) for j in range(i + 1, len(ps))) if len(ps) > 1 else 0.0
    sp = "".join(p["species"] for p in ps)
    rows.append((rid, sp, sep, req["setup"]["duration"],
                 math.sqrt(e2[3][0] / e2[3][1]) / cm.L if e2[3][1] else float("nan"),
                 math.sqrt(e2[1e9][0] / e2[1e9][1]) / cm.L if e2[1e9][1] else float("nan")))
print("%-28s %-9s %6s %5s %9s %9s" % ("request", "species", "minsep", "T", "RMSE/L<=3", "full"))
for r in rows:
    print("%-28s %-9s %6.2f %5.1f %9.4f %9.4f" % r)
