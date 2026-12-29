"""Score the round-1 repeat and perturbation tests (2026-12-29/r1/lab-keystone 001, 002).
D(a,b) = RMSE/L over shared sample times, measured positions (tracker).
Also scores each run against P-0057 predict() (full-run RMSE/L).
Metric = official (tools/editor.py traj_error): sqrt(mean over particle-samples of squared 2D distance)/L.
Run: python3 -B -I score_r1_repeat_2026-12-29.py
"""
import importlib.util, json, math
REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"

def load(p): return json.load(open(p))

def rmse_over_L(a, b):
    am = {round(s["t"], 6): {q["id"]: q["pos"] for q in s["particles"]} for s in a["samples"]}
    se = n = shared = 0
    for s in b["samples"]:
        t = round(s["t"], 6)
        if t not in am: continue
        shared += 1
        for q in s["particles"]:
            o = am[t][q["id"]]
            se += (q["pos"][0]-o[0])**2 + (q["pos"][1]-o[1])**2; n += 1
    return (math.sqrt(se/n)/10.0 if n else float("nan")), shared

def onset_time(res, thresh=2.5):
    # first sample time at which any pair is closer than thresh (measured)
    for s in res["samples"]:
        ps = [q["pos"] for q in s["particles"]]
        for i in range(len(ps)):
            for j in range(i+1, len(ps)):
                if math.dist(ps[i], ps[j]) < thresh: return s["t"]
    return None

spec = importlib.util.spec_from_file_location("p57", REPO + "/papers/P-0057/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

R = {
  "001 (repeat)": "2026-12-29/r1/lab-keystone/001",
  "002 (x+0.01)": "2026-12-29/r1/lab-keystone/002",
  "orig 2026-12-28/r3/002": "2026-12-28/r3/lab-keystone/002",
}
res = {k: load(f"{REPO}/results/{v}.json") for k, v in R.items()}
for k, v in res.items():
    print(f"{k:24s} onset(<2.5)={onset_time(v)}  nsamples={len(v['samples'])}  events={len(v.get('events',[]))}")

print()
D1, sh1 = rmse_over_L(res["orig 2026-12-28/r3/002"], res["001 (repeat)"])
D2, sh2 = rmse_over_L(res["001 (repeat)"], res["002 (x+0.01)"])
D3, sh3 = rmse_over_L(res["orig 2026-12-28/r3/002"], res["002 (x+0.01)"])
print(f"D(orig, repeat001)    = {D1:.4f}  shared={sh1}")
print(f"D(repeat001, x+0.01)  = {D2:.4f}  shared={sh2}")
print(f"D(orig, x+0.01)       = {D3:.4f}  shared={sh3}")

print()
for k, rid in R.items():
    req = load(f"{REPO}/requests/{rid}.json")
    pred = m.predict(req["setup"])
    meas = res[k]["samples"]
    se = n = 0
    for a, b in zip(pred, meas):
        for pa, pb in zip(a["particles"], b["particles"]):
            se += (pa["pos"][0]-pb["pos"][0])**2 + (pa["pos"][1]-pb["pos"][1])**2; n += 1
    print(f"P-0057 vs {k:24s}: full RMSE/L = {math.sqrt(se/n)/10.0:.4f}")
