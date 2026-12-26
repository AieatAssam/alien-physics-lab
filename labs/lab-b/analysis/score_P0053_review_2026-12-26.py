import json, math, sys, importlib.util
REPO = sys.argv[1]
spec = importlib.util.spec_from_file_location("p0053", REPO + "/papers/P-0053/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
L = 10.0
ids = ["001","002","003","004","005","006","007","008"]
for i in ids:
    req = json.load(open(f"{REPO}/requests/2026-12-25/r3/lab-b/{i}.json"))
    res = json.load(open(f"{REPO}/results/2026-12-25/r3/lab-b/{i}.json"))
    setup = req["setup"]
    pred = m.predict(setup)
    pm = {round(s["t"],6): s for s in pred}
    se = []; n = 0
    maxd_t = {}
    for s in res["samples"]:
        t = round(s["t"],6)
        if t not in pm: continue
        for p_meas, p_pred in zip(s["particles"], pm[t]["particles"]):
            dx = p_meas["pos"][0]-p_pred["pos"][0]; dy = p_meas["pos"][1]-p_pred["pos"][1]
            se.append(dx*dx+dy*dy); n += 1
    rmse = math.sqrt(sum(se)/len(se))
    rl = rmse / L
    sp = "".join(p["species"] for p in setup["particles"])
    r0 = math.dist(setup["particles"][0]["pos"], setup["particles"][1]["pos"])
    # tracker stays within chamber check
    print(f"{i} {sp} r0={r0:.2f} T={setup['duration']} n={n} RMSE/L={rl:.4f} {'PASS' if rl<=0.036 else 'FAIL'}  status={res['status']} events={len(res['events'])}")
