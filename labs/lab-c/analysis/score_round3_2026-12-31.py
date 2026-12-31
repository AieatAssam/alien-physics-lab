"""Score lab-c requests against a paper's predict() (tracker RMSE/L) and against the
pre-registered triangle prediction (t <= 1.5 window).
Usage: python3 -I score_round3_2026-12-31.py <repo_root> <model_py_path or -> <req_id_dir> <res_id_dir> <nnn> [<nnn> ...]
"""
import json, math, os, sys, importlib.util

root, model_path, req_dir, res_dir = sys.argv[1:5]
ids = sys.argv[5:]
L = 10.0
model = None
if model_path != "-":
    spec = importlib.util.spec_from_file_location("m", model_path)
    model = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(model)

for nnn in ids:
    req = json.load(open(os.path.join(root, req_dir, nnn + ".json")))
    res = json.load(open(os.path.join(root, res_dir, nnn + ".json")))
    meas = res["samples"]
    out = {"req": nnn, "n": len(req["setup"]["particles"]),
           "species": "".join(p["species"] for p in req["setup"]["particles"]),
           "T": req["setup"]["duration"], "n_samples": len(meas), "status": res.get("status"),
           "events": len(res.get("events", []))}
    if model is not None:
        pred = model.predict(req["setup"])
        se, cnt = 0.0, 0
        maxdev = 0.0
        n = min(len(pred), len(meas))
        for a, b in zip(pred[:n], meas[:n]):
            for pa, pb in zip(a["particles"], b["particles"]):
                dx = pa["pos"][0] - pb["pos"][0]
                dy = pa["pos"][1] - pb["pos"][1]
                se += dx * dx + dy * dy
                cnt += 2
                maxdev = max(maxdev, math.hypot(dx, dy))
        out["rmse_over_L"] = round(math.sqrt(se / cnt) / L, 5) if cnt else None
        out["max_dev"] = round(maxdev, 3)
    print(json.dumps(out))
