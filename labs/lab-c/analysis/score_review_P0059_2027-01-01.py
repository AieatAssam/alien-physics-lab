"""Score lab-c review runs 2027-01-01/r1/lab-c/001-004 against P-0059 predict() (tracker RMSE/L, by time window).
Usage: python3 -I score_review_P0059_2027-01-01.py <repo_root> <model.py>
"""
import json, math, sys, importlib.util, os
root, model_path = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("m", model_path)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
L = 10.0
for n in ["001", "002", "003", "004"]:
    req = json.load(open(os.path.join(root, "requests/2027-01-01/r1/lab-c", n + ".json")))
    res = json.load(open(os.path.join(root, "results/2027-01-01/r1/lab-c", n + ".json")))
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
    print(json.dumps({"req": n, "n": len(req["setup"]["particles"]), "full_rmse_over_L": full[0], "full_max_dev": full[1],
                      "t<=2_rmse_over_L": t2[0], "t<=2_max_dev": t2[1]}))
