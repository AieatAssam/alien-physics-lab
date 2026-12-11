import sys, os, json
root = sys.argv[1]
sys.path.insert(0, os.path.join(root, "out/labs/lab-b/analysis"))
import lawlib
base = os.path.join(root, "requests/2026-12-10/r3/lab-b")
rbase = os.path.join(root, "results/2026-12-10/r3/lab-b")
for n in ["001","002","003","004","005"]:
    req = os.path.join(base, n + ".json"); res = os.path.join(rbase, n + ".json")
    if not (os.path.exists(req) and os.path.exists(res)):
        print(n, "missing"); continue
    full = lawlib.score(req, res)
    t10 = lawlib.score(req, res, tmax=10.0)
    d = json.load(open(req))["setup"]
    print(n, "N=%d T=%g full=%.4f t<=10=%.4f minsep_meas=%.2f (t=%s) status=%s" % (
        len(d["particles"]), d["duration"], full["rmse_over_L"], t10["rmse_over_L"],
        full["min_sep_meas"], full["t_min"], json.load(open(res)).get("status", "")))
