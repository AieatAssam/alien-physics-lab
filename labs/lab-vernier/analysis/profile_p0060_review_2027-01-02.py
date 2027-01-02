"""Error profile vs time for P-0060 review runs 002-004 (official 2-D RMSE/L per time bin).
t = 0 error is essentially the tracker noise (predicted t=0 positions equal the setup positions).
Usage: python3 -I profile_p0060_review_2027-01-02.py <repo_root>
"""
import importlib.util, json, math, os, sys
root = sys.argv[1]
spec = importlib.util.spec_from_file_location("p60", os.path.join(root, "papers/P-0060/model.py"))
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
for n in (2, 3, 4):
    req = json.load(open(os.path.join(root, f"requests/2027-01-02/r2/lab-vernier/{n:03d}.json")))
    res = json.load(open(os.path.join(root, f"results/2027-01-02/r2/lab-vernier/{n:03d}.json")))
    pred = mod.predict(req["setup"])
    table = {round(s["t"], 9): {p["id"]: p["pos"] for p in s["particles"]} for s in pred}
    bins = {}
    for s in res["samples"]:
        t = round(s["t"], 9)
        for p in s["particles"]:
            q = table[t][p["id"]]
            d2 = (q[0] - p["pos"][0]) ** 2 + (q[1] - p["pos"][1]) ** 2
            b = min(int(t // 5), 5)  # bins 0-5, 5-10, ... 25-30
            bins.setdefault(b, []).append(d2)
    row = {f"t{5*b}-{5*b+5}": round(math.sqrt(sum(v) / len(v)) / 10, 3) for b, v in sorted(bins.items())}
    t0 = [sum((table[0.0][p["id"]][c] - p["pos"][c]) ** 2 for c in range(2)) for p in res["samples"][0]["particles"]]
    row["t0_rmse_over_L"] = round(math.sqrt(sum(t0) / len(t0)) / 10, 4)
    print(n, json.dumps(row))
