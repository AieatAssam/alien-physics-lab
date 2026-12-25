import json, math, importlib.util, sys
ROOT = sys.argv[1]
spec = importlib.util.spec_from_file_location("p53", f"{ROOT}/papers/P-0053/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
L = 10.0
def score(req_id):
    req = json.load(open(f"{ROOT}/requests/2026-12-25/r1/lab-keystone/{req_id}.json"))
    res = json.load(open(f"{ROOT}/results/2026-12-25/r1/lab-keystone/{req_id}.json"))
    pred = m.predict(req["setup"])
    seps = [math.dist(p["pos"], q["pos"]) for p, q in [(req["setup"]["particles"][0], req["setup"]["particles"][1])]]
    r0 = seps[0]
    def rmse(tmax):
        se, n = 0.0, 0
        for ps, rs in zip(pred, res["samples"]):
            assert abs(ps["t"] - rs["t"]) < 1e-9
            if ps["t"] > tmax + 1e-9: break
            for a, b in zip(ps["particles"], rs["particles"]):
                se += (a["pos"][0]-b["pos"][0])**2 + (a["pos"][1]-b["pos"][1])**2; n += 1
        return math.sqrt(se/n)/L
    # min separation in measured track (for contact context)
    mind = min(math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"]) for s in res["samples"])
    return dict(id=req_id, r0=round(r0,3), min_sep_meas=round(mind,3), rmse_t2=round(rmse(2.0),4), rmse_full=round(rmse(1e9),4))
out = [score(i) for i in ["001","002","003","004","005","006"]]
for o in out: print(o)
