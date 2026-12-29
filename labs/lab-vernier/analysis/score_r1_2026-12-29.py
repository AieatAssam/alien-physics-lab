"""Scores round-1 (2026-12-29/r1/lab-vernier 001-006) against the pre-registered windows in
labs/lab-vernier/analysis/prereg_r1_2026-12-29.json, using the frozen charge-mass model
(labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py). Bars fixed before results: <= 0.024 holds, > 0.05 fails.
Run with -I:  python3 -I score_r1_2026-12-29.py <repo>
"""
import importlib.util
import json
import math
import os
import sys

repo = sys.argv[1]
L = 10.0
spec = importlib.util.spec_from_file_location("cm", os.path.join(repo, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cm)
pre = json.load(open(os.path.join(repo, "labs/lab-vernier/analysis/prereg_r1_2026-12-29.json")))
for num in sorted(pre):
    rid = "2026-12-29/r1/lab-vernier/" + num
    req = json.load(open(os.path.join(repo, "requests/2026-12-29/r1/lab-vernier", num + ".json")))
    res = json.load(open(os.path.join(repo, "results/2026-12-29/r1/lab-vernier", num + ".json")))
    pred = cm.predict(req["setup"])
    pmap = {round(s["t"], 6): s for s in pred}
    w = pre[num]["score_window_end"]
    sq = n = 0
    for s in res["samples"]:
        t = round(s["t"], 6)
        if t > w + 1e-9 or t not in pmap:
            continue
        for mp, op in zip(pmap[t]["particles"], s["particles"]):
            for k in range(2):
                d = mp["pos"][k] - op["pos"][k]
                sq += d * d
                n += 1
    rmse = math.sqrt(sq / n) / L
    verdict = "holds" if rmse <= 0.024 else ("fails" if rmse > 0.05 else "marginal")
    print(rid, pre[num]["species"], "sep", pre[num]["initial_sep"], "T", pre[num]["T"], "window", w,
          "n", n, "RMSE/L %.4f" % rmse, verdict, "status", res.get("status"), "cost", res.get("cost"))
