import json, math
REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
L = 10.0
for k in ["001", "002", "003", "004"]:
    req = json.load(open(f"{REPO}/requests/2026-12-07/r1/lab-b/{k}.json"))
    res = json.load(open(f"{REPO}/results/2026-12-07/r1/lab-b/{k}.json"))
    P = req["setup"]["particles"]
    se, n = 0.0, 0
    for s in res["samples"]:
        t = s["t"]
        for i, p in enumerate(s["particles"]):
            x0, v0 = P[i]["pos"], P[i]["vel"]
            # zero-force null: straight-line motion (no walls within this window assumed; check below)
            q = [x0[0] + v0[0]*t, x0[1] + v0[1]*t]
            se += (p["pos"][0]-q[0])**2 + (p["pos"][1]-q[1])**2; n += 2
    print(k, "null rmse/L (straight-line)", round(math.sqrt(se/n)/L, 5))
