"""Score P-0057 (lab-keystone) model against lab-b review runs.
Usage: python3 -I score_P0057_review_2026-12-29.py <model.py> <result.json> [...]
RMSE/L = sqrt(mean over samples, particles, coords of squared error) / L.
"""
import importlib.util, json, math, sys

L = 10.0
model_path = sys.argv[1]
spec = importlib.util.spec_from_file_location("m", model_path)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

for rpath in sys.argv[2:]:
    res = json.load(open(rpath))
    rid = res["request_id"]
    req_path = rpath.replace("results/", "requests/")
    req = json.load(open(req_path))
    setup = req["setup"]
    pred = m.predict(setup)
    meas = res["samples"]
    n = min(len(pred), len(meas))
    se, cnt = 0.0, 0
    per_t = {}
    for k in range(n):
        pp = pred[k]["particles"]
        mp = meas[k]["particles"]
        t = meas[k]["t"]
        e = 0.0
        for a, b in zip(pp, mp):
            dx = a["pos"][0] - b["pos"][0]
            dy = a["pos"][1] - b["pos"][1]
            e += dx * dx + dy * dy
            cnt += 2
        se += e
        if round(t, 6) in (0.5, 1.0, 2.0, 5.0, 10.0, 20.0, 30.0):
            per_t[round(t, 6)] = math.sqrt(e / (2 * len(pp))) / L
    rmse = math.sqrt(se / cnt) / L
    sp = "".join(p["species"] for p in setup["particles"])
    print(f"{rid} N={len(setup['particles'])} species={sp} samples={n} RMSE/L={rmse:.4f} "
          + " ".join(f"t{t:g}={v:.4f}" for t, v in sorted(per_t.items())))
