"""Plumbline (lab-a): judge-style check of P-0039 model.py on candidate evidence runs (full run, RMSE/L, L = 10).
Usage: python3 -I eval_P0039_2026-12-01.py <repo_root> <paper_dir> <rid> [<rid> ...]
"""
import importlib.util, json, math, os, sys
ROOT, PAPER, RIDS = sys.argv[1], sys.argv[2], sys.argv[3:]
spec = importlib.util.spec_from_file_location("p39", os.path.join(PAPER, "model.py"))
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
for rid in RIDS:
    req = json.load(open(os.path.join(ROOT, "requests", rid + ".json")))
    res = json.load(open(os.path.join(ROOT, "results", rid + ".json")))
    setup = req["setup"]
    try:
        pred = mod.predict(setup)
    except ValueError as e:
        print(rid, "REFUSED:", e); continue
    obs = res["samples"]
    assert len(pred) == len(obs), (rid, len(pred), len(obs))
    se, cnt, min_meas = 0.0, 0, 1e9
    for p, o in zip(pred, obs):
        assert abs(p["t"] - o["t"]) < 1e-9
        pm = {q["id"]: q["pos"] for q in p["particles"]}
        om = {q["id"]: q["pos"] for q in o["particles"]}
        ids = sorted(om)
        for a in ids:
            for b in ids:
                if a < b:
                    min_meas = min(min_meas, math.dist(om[a], om[b]))
        for k in pm:
            for c in range(2):
                se += (pm[k][c] - om[k][c]) ** 2; cnt += 1
    print(rid, "".join(p["species"] for p in setup["particles"]), "T", setup["duration"],
          "RMSE/L", round(math.sqrt(se / cnt) / 10.0, 5), "min measured pair sep", round(min_meas, 3))
