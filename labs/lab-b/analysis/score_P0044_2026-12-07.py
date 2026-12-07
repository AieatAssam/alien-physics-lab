import json, math, importlib.util
REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p44", REPO + "/papers/P-0044/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
L = 10.0
for k in ["001", "002", "003", "004"]:
    req = json.load(open(f"{REPO}/requests/2026-12-07/r1/lab-b/{k}.json"))
    res = json.load(open(f"{REPO}/results/2026-12-07/r1/lab-b/{k}.json"))
    setup = req["setup"]
    sp = [p["species"] for p in setup["particles"]]
    r0 = [math.dist(setup["particles"][i]["pos"], setup["particles"][j]["pos"])
          for i in range(len(sp)) for j in range(i + 1, len(sp))]
    pred = m.predict(setup)
    minsep = min(math.dist(s["particles"][i]["pos"], s["particles"][j]["pos"])
                 for s in res["samples"] for i in range(len(sp)) for j in range(i+1, len(sp)))
    pm = {round(s["t"], 6): s for s in pred}
    se, n = 0.0, 0
    for s in res["samples"]:
        q_s = pm.get(round(s["t"], 6))
        if q_s is None: continue
        for i, p in enumerate(s["particles"]):
            q = q_s["particles"][i]["pos"]
            se += (p["pos"][0]-q[0])**2 + (p["pos"][1]-q[1])**2; n += 2
    rmse = math.sqrt(se/n)/L
    tail = [s for s in res["samples"] if s["t"] > 2.9]
    print(f"{k} N={len(sp)} sp={''.join(sp)} T={setup['duration']} r0=[{min(r0):.2f},{max(r0):.2f}] "
          f"samples={len(res['samples'])} matched={n//(2*len(sp))} minsep_meas={minsep:.2f} rmse/L={rmse:.5f} "
          f"bar={3*0.007} pass={rmse<=3*0.007}")
