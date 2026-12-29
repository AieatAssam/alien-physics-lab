import json, math
D = "/home/runner/work/alien-physics-lab/alien-physics-lab"
for i in range(1, 7):
    rid = f"{i:03d}"
    res = json.load(open(f"{D}/results/2026-12-28/r3/lab-a/{rid}.json"))
    req = json.load(open(f"{D}/requests/2026-12-28/r3/lab-a/{rid}.json"))
    import glob
    pr = json.load(open(glob.glob(f"{D}/labs/lab-a/analysis/preds_2026-12-28_r3/{rid}.json")[0]))
    pred = {round(float(k), 6): v for k, v in pr["predictions"]["H1_11"].items()}
    se = n = 0; tmax = 0.0
    for s in res["samples"]:
        t = round(s["t"], 6)
        if t > 1.0 + 1e-9 or t not in pred: continue
        tmax = max(tmax, t)
        for q in s["particles"]:
            for k in range(2):
                se += (pred[t][q["id"]][k] - q["pos"][k]) ** 2; n += 1
    sp = "".join(p["species"] for p in req["setup"]["particles"])
    dist = math.dist(req["setup"]["particles"][0]["pos"], req["setup"]["particles"][1]["pos"]) if len(req["setup"]["particles"])==2 else None
    print(rid, sp, "sep", round(dist,2) if dist else None, "T<=", tmax, "RMSE/L", round(math.sqrt(se/n)/10, 4) if n else None, "n", n)
