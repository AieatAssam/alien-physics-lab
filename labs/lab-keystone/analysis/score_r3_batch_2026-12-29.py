import importlib.util, json, math, statistics
REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p55", REPO + "/papers/P-0055/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

def rmse(pairs):
    se = n = 0
    for a, b in pairs:
        for pa, pb in zip(a["particles"], b["particles"]):
            se += (pa["pos"][0]-pb["pos"][0])**2 + (pa["pos"][1]-pb["pos"][1])**2; n += 1
    return math.sqrt(se/n)/10.0

def first_below(samples, thr=2.5):
    for s in samples:
        p = s["particles"]
        for i in range(len(p)):
            for j in range(i+1, len(p)):
                if math.dist(p[i]["pos"], p[j]["pos"]) < thr: return s["t"]
    return None

rows = []
for k in range(1, 11):
    rid = f"2026-12-28/r3/lab-keystone/{k:03d}"
    req = json.load(open(f"{REPO}/requests/{rid}.json"))
    res = json.load(open(f"{REPO}/results/{rid}.json"))
    pred = m.predict(req["setup"]); meas = res["samples"]
    full = rmse(zip(pred, meas))
    t2 = rmse([(a,b) for a,b in zip(pred,meas) if a["t"] <= 2.0])
    snaps = []
    for T in [5,10,15,20,25,30]:
        a = min(pred, key=lambda s: abs(s["t"]-T)); b = min(meas, key=lambda s: abs(s["t"]-T))
        snaps.append(round(rmse([(a,b)]),3))
    rows.append((k, len(req["setup"]["particles"]), round(full,4), round(t2,4), snaps, first_below(pred), first_below(meas)))
    print(f"{k:03d} N={rows[-1][1]} full={full:.4f} t<=2={t2:.4f} snaps={snaps} predOnset={first_below(pred)} measOnset={first_below(meas)}")
fulls = [r[2] for r in rows]
print("median full", round(statistics.median(fulls),4), "max", max(fulls), "min", min(fulls))
