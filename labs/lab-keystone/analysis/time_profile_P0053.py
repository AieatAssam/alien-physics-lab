import json, math, importlib.util, sys
ROOT = sys.argv[1]
spec = importlib.util.spec_from_file_location("p53", f"{ROOT}/papers/P-0053/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for rid in ["001","002","003","004","005","006"]:
    req = json.load(open(f"{ROOT}/requests/2026-12-25/r1/lab-keystone/{rid}.json"))
    res = json.load(open(f"{ROOT}/results/2026-12-25/r1/lab-keystone/{rid}.json"))
    pred = m.predict(req["setup"])
    row = []
    for tb in [0.5, 1, 2, 4, 8, 15, 30]:
        se=n=0
        for ps, rs in zip(pred, res["samples"]):
            if ps["t"] > tb + 1e-9: break
            for a,b in zip(ps["particles"], rs["particles"]):
                se += (a["pos"][0]-b["pos"][0])**2+(a["pos"][1]-b["pos"][1])**2; n+=1
        row.append(f"t<={tb}:{math.sqrt(se/n)/10:.4f}")
    # first time the cumulative window error exceeds 0.036
    first=None
    for k in range(1,len(pred)):
        se=n=0
        for ps, rs in zip(pred[:k+1], res["samples"][:k+1]):
            for a,b in zip(ps["particles"], rs["particles"]):
                se += (a["pos"][0]-b["pos"][0])**2+(a["pos"][1]-b["pos"][1])**2; n+=1
        if math.sqrt(se/n)/10 > 0.036: first = pred[k]["t"]; break
    print(rid, " ".join(row), "first cumulative>0.036 at t=", first)
