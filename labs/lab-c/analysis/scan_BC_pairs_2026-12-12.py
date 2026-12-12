# Scan all lab-c research results for exactly-two-particle B,C runs (any velocity) and score them against the P-0036 pair law.
# Usage: <repo_root> <scorer_path>
import sys, glob, json, math, os, importlib.util
import numpy as np
root, scorer = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("sc", scorer)
sc = importlib.util.module_from_spec(spec)
sys.argv = [scorer, root]
spec.loader.exec_module(sc)
sc.H = 0.002
L = 10.0
rows = []
for rf in sorted(glob.glob(os.path.join(root, "requests/*/r*/lab-c/*.json"))):
    req = json.load(open(rf))
    day_rnd = rf.split("requests/")[1].split("/lab-c/")[0]          # e.g. 2026-12-10/r2
    rid = os.path.basename(rf)[:-5]
    setup = req["setup"]
    sp = sorted(p["species"] for p in setup["particles"])
    if sp != ["B", "C"] or len(setup["particles"]) != 2:
        continue
    res_path = os.path.join(root, "results", day_rnd, "lab-c", rid + ".json")
    if not os.path.exists(res_path):
        continue
    res = json.load(open(res_path))
    if res.get("status") != "ok" or not res.get("samples"):
        continue
    times = [s["t"] for s in res["samples"]]
    meas = np.array([[q["pos"] for q in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]])
    # species order as given in the request, to match the model's species list
    order = [p["species"] for p in setup["particles"]]
    pred = sc.predict_path(setup, times)
    err = pred - meas
    r0 = math.dist(setup["particles"][0]["pos"], setup["particles"][1]["pos"])
    spds = [math.hypot(*p["vel"]) for p in setup["particles"]]
    full = math.sqrt(np.mean(err**2)) / L
    t15 = math.sqrt(np.mean(err[np.array(times) <= 15]**2)) / L
    rows.append((day_rnd, rid, r0, max(spds), setup["duration"], full, t15))
for r in rows:
    print(f"{r[0]}/{r[1]}  r0={r[2]:.2f} max_speed={r[3]:.2f} T={r[4]:.0f}  RMSE/L full={r[5]:.4f} t<=15={r[6]:.4f}  {'IN-DOMAIN r0 in [4,7]' if 4.0 <= r[2] <= 7.0 else 'outside r0 [4,7]'}")
print("n runs", len(rows))
