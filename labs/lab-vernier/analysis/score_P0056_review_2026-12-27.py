"""Vernier scorer for the P-0056 review (lab-a, single free particle, species A/B/C, specular walls).

Run read-only on the repo with -I:
  python3 -I score_P0056_review_2026-12-27.py <request_id> [<request_id> ...]

Replays P-0056's own predict() on each request setup and reports:
  rmse_L_whole : pooled RMSE over all samples/coords divided by L = 10 (the review metric)
  rmse_L_t<=2  : same over t <= 2
  pass         : rmse_L_whole <= 3 * predicted_error (0.024), the pre-registered bar
  in_domain    : single particle, species in A/B/C
Bars are the ones in notebook round 2 (2026-12-27). Do not change them after results.
"""
import importlib.util
import json
import math
import os
import sys

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
L = 10.0
PAPER_DIR = os.path.join(REPO, "papers", "P-0056")
PRED_ERR = 0.008
BAR = 3 * PRED_ERR
SPECIES = ("A", "B", "C")


def load_json(p):
    with open(p) as f:
        return json.load(f)


def load_predict():
    spec = importlib.util.spec_from_file_location("model_P0056", os.path.join(PAPER_DIR, "model.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.predict


def score(rid, predict):
    date, rnd, lab, num = rid.split("/")
    req = load_json(os.path.join(REPO, "requests", date, rnd, lab, num + ".json"))
    res = load_json(os.path.join(REPO, "results", date, rnd, lab, num + ".json"))
    if res.get("status") != "ok":
        return {"rid": rid, "error": "result status " + str(res.get("status"))}
    setup = req["setup"]
    parts = setup["particles"]
    in_dom = len(parts) == 1 and parts[0]["species"] in SPECIES
    pred = predict(setup)
    pmap = {round(s["t"], 6): s for s in pred}
    sq_all = sq_w = 0.0
    n_all = n_w = 0
    for s in res["samples"]:
        t = round(s["t"], 6)
        if t not in pmap:
            continue
        for mp, op in zip(pmap[t]["particles"], s["particles"]):
            for k in range(2):
                d = mp["pos"][k] - op["pos"][k]
                sq_all += d * d
                n_all += 1
                if t <= 2.0:
                    sq_w += d * d
                    n_w += 1
    r_all = math.sqrt(sq_all / n_all) / L if n_all else float("nan")
    r_w = math.sqrt(sq_w / n_w) / L if n_w else float("nan")
    return {
        "rid": rid, "in_domain": in_dom, "species": parts[0]["species"], "T": setup["duration"],
        "rmse_L_whole": round(r_all, 4), "rmse_L_t<=2": round(r_w, 4),
        "bar": round(BAR, 4), "pass": bool(in_dom and r_all <= BAR),
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(0)
    predict = load_predict()
    for rid in sys.argv[1:]:
        print(json.dumps(score(rid, predict)))
