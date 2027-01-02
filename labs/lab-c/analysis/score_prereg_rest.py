import json, math, sys
root, prereg_path, req_path, res_path = sys.argv[1:5]
pr = json.load(open(prereg_path)); res = json.load(open(res_path))
L = 10.0
def score(tmax):
    se = cnt = 0; mx = 0.0; worst_at = None
    for s in pr["samples"]:
        if s["t"] > tmax + 1e-9: break
        m = res["samples"][round(s["t"] / 0.01)]
        assert abs(m["t"] - s["t"]) < 1e-9
        for k, p in enumerate(s["pos"]):
            q = m["particles"][k]["pos"]
            d = math.hypot(p[0]-q[0], p[1]-q[1])
            se += d*d; cnt += 2
            if d > mx: mx = d; worst_at = (s["t"], k)
    return round(math.sqrt(se/cnt)/L, 4), round(mx, 3), worst_at
print("rmse_over_L t<=1.5, max_dev, where:", score(1.5))
print("rmse_over_L t<=2.0, max_dev, where:", score(2.0))
s = [x for x in pr["samples"] if abs(x["t"]-1.5)<1e-9][0]
m = res["samples"][150]
print("dev at t=1.5 per particle:", [round(math.dist(s["pos"][k], m["particles"][k]["pos"]),3) for k in range(3)])
print("measured min pair sep C-C over t<=1.5:", round(min(math.dist(x["particles"][1]["pos"], x["particles"][2]["pos"]) for x in res["samples"] if x["t"] <= 1.5+1e-9),3))
print("events:", res.get("events"))
