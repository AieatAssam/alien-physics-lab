import json, math, sys, importlib.util
spec = importlib.util.spec_from_file_location("m", sys.argv[1]); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
BASE = sys.argv[2]
for rid in ["010", "011"]:
    req = json.load(open(f"{BASE}/requests/2026-12-26/r1/lab-a/{rid}.json"))
    res = json.load(open(f"{BASE}/results/2026-12-26/r1/lab-a/{rid}.json"))
    pred = {round(s["t"], 9): s["particles"] for s in m.predict(req["setup"])}
    se = n = 0; worst = 0
    for s in res["samples"]:
        t = round(s["t"], 9)
        for q in s["particles"]:
            pp = pred[t][q["id"]]["pos"]
            e = sum((pp[k] - q["pos"][k]) ** 2 for k in range(2))
            se += e; n += 2; worst = max(worst, math.sqrt(e))
    print(rid, "RMSE/L", round(math.sqrt(se / n) / 10, 5), "max abs dev", round(worst, 4), "nsamp", len(res["samples"]))
