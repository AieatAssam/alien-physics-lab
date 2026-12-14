"""Time trace of model error and separation for one lab-vernier run. Usage: python3 -I trace_run_2026-12-14.py <root> <request_id>"""
import importlib.util, json, math, os, sys
ROOT, RID = sys.argv[1], sys.argv[2]
d = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("cm", os.path.join(d, "charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)
rq = os.path.join(ROOT, "requests", RID.split("/")[0], RID.split("/")[1], "lab-vernier", RID.split("/")[3] + ".json")
req = json.load(open(rq)); res = json.load(open(rq.replace("requests", "results")))
pred = {round(s["t"], 9): s["particles"] for s in cm.predict(req["setup"])}
for s in res["samples"][::max(1, len(res["samples"]) // 40)]:
    t = round(s["t"], 9); obs = {p["id"]: p["pos"] for p in s["particles"]}
    p = pred[t]
    err = math.sqrt(sum((p[k]["pos"][c] - obs[k][c]) ** 2 for k in range(len(p)) for c in range(2)) / (2 * len(p))) / cm.L
    sep = math.dist(obs[0], obs[1])
    print("t=%6.2f  sep_obs=%5.2f  rmse/L=%.4f  obs0=%s obs1=%s" % (t, sep, err, [round(x, 2) for x in obs[0]], [round(x, 2) for x in obs[1]]))
