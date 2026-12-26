"""Score a paper model against result files: RMSE over all coords / L, per run. Usage: score_generic_r3.py MODEL.py REQ_JSON:RES_JSON ..."""
import json, math, sys, importlib.util
spec = importlib.util.spec_from_file_location("m", sys.argv[1]); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for pair in sys.argv[2:]:
    rq, rs = pair.split(":")
    req = json.load(open(rq)); res = json.load(open(rs))
    try:
        pred = {round(s["t"], 9): s["particles"] for s in m.predict(req["setup"])}
    except Exception as e:
        print(req["request_id"], "PREDICT REFUSED:", e); continue
    se = n = 0; worst = 0.0; tmax = 0.0
    for s in res["samples"]:
        t = round(s["t"], 9)
        if t not in pred: continue
        tmax = max(tmax, t)
        for q in s["particles"]:
            pp = pred[t][q["id"]]["pos"]
            e = sum((pp[k] - q["pos"][k]) ** 2 for k in range(2))
            se += e; n += 2; worst = max(worst, math.sqrt(e))
    rmse = math.sqrt(se / n) / 10 if n else float("nan")
    print(f"{req['request_id']} N={len(req['setup']['particles'])} T={req['setup']['duration']} RMSE/L={rmse:.4f} maxdev={worst:.3f} tmax={tmax} cost={res.get('cost')}")
