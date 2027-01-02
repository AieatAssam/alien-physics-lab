"""Score lab-c review runs 2027-01-02/r1/lab-c/002-004 against P-0060 predict() (tracker RMSE/L).
Usage: python3 -I score_review_P0060_2027-01-02.py <repo_root> <model.py>
"""
import json, math, sys, importlib.util, os
root, model_path = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("m", model_path)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
L = 10.0
SPECIES = {"A", "B", "C"}
for n in ["002", "003", "004"]:
    req = json.load(open(os.path.join(root, "requests/2027-01-02/r1/lab-c", n + ".json")))
    res = json.load(open(os.path.join(root, "results/2027-01-02/r1/lab-c", n + ".json")))
    parts = req["setup"]["particles"]
    sp = [p["species"] for p in parts]
    seps = [math.dist(parts[i]["pos"], parts[j]["pos"]) for i in range(len(parts)) for j in range(i+1, len(parts))]
    in_domain = (all(s in SPECIES for s in sp) and len(parts) <= 8 and
                 all(3.5 <= r <= 9.0 for r in seps) and req["setup"]["duration"] <= 30)
    pred = m.predict(req["setup"]); meas = res["samples"]
    def window(tmax):
        se = cnt = 0; mx = 0.0
        for a, b in zip(pred, meas):
            if a["t"] > tmax + 1e-9: break
            for pa, pb in zip(a["particles"], b["particles"]):
                dx = pa["pos"][0] - pb["pos"][0]; dy = pa["pos"][1] - pb["pos"][1]
                se += dx*dx + dy*dy; cnt += 2; mx = max(mx, math.hypot(dx, dy))
        return round(math.sqrt(se/cnt)/L, 4), round(mx, 2)
    full = window(1e9); t2 = window(2.0)
    print(json.dumps({"req": n, "n": len(parts), "species": "".join(sp), "in_domain": in_domain,
                      "sep_min": round(min(seps), 3), "sep_max": round(max(seps), 3),
                      "cost": res.get("cost"), "n_samples_meas": len(meas), "n_samples_pred": len(pred),
                      "full_rmse_over_L": full[0], "full_max_dev": full[1],
                      "t<=2_rmse_over_L": t2[0], "t<=2_max_dev": t2[1],
                      "pass_1.8": full[0] <= 1.8}))
