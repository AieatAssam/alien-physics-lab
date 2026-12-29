"""Vernier review scorer for P-0057 (lab-keystone, pair-sum law, A/B/C, 1-4 particles, pair separations 3.5-9, T<=30).

Read-only on the repo. Run with -I:
  python3 -I score_P0057_review_2026-12-29.py <repo> list
  python3 -I score_P0057_review_2026-12-29.py <repo> score <rid> [<rid> ...]

For each request id: loads our request and result, checks the claim domain as written
(species in A/B/C, 1..4 particles, every initial pairwise distance in [3.5, 9], status ok),
replays P-0057 predict() on the request setup, and reports pooled RMSE / L (L = 10) over all
samples, particles and coordinates. Pass bar (review rule): RMSE/L <= 3 * 0.6 = 1.8.
"""
import glob
import importlib.util
import json
import math
import os
import sys

L = 10.0
SPECIES = ("A", "B", "C")
PRED_ERR = 0.6
BAR = 3 * PRED_ERR
DOM_LO, DOM_HI = 3.5, 9.0
N_MAX = 4


def load(p):
    with open(p) as f:
        return json.load(f)


def load_predict(repo):
    path = os.path.join(repo, "papers", "P-0057", "model.py")
    spec = importlib.util.spec_from_file_location("model_P0057", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.predict


def in_domain(setup):
    parts = setup["particles"]
    if not 1 <= len(parts) <= N_MAX:
        return False, "count"
    if any(p["species"] not in SPECIES for p in parts):
        return False, "species"
    for i in range(len(parts)):
        for j in range(i + 1, len(parts)):
            d = math.dist(parts[i]["pos"], parts[j]["pos"])
            if not DOM_LO - 1e-3 <= d <= DOM_HI + 1e-3:
                return False, "sep %.3f" % d
    return True, "ok"


def score(repo, predict, rid):
    date, rnd, lab, num = rid.split("/")
    base = os.path.join(repo, "%s", date, rnd, lab, num + ".json")
    req = load(base % "requests")
    res_path = base % "results"
    if not os.path.exists(res_path):
        return {"rid": rid, "error": "no result"}
    res = load(res_path)
    if res.get("status") != "ok":
        return {"rid": rid, "error": "status " + str(res.get("status"))}
    setup = req["setup"]
    ok, why = in_domain(setup)
    out = {"rid": rid, "N": len(setup["particles"]), "T": setup["duration"],
           "species": "".join(p["species"] for p in setup["particles"]),
           "in_domain": ok, "why": why, "account": req.get("account")}
    if not ok:
        return out
    try:
        pred = predict(setup)
    except ValueError as e:
        out["in_domain"] = False
        out["why"] = "predict refused: " + str(e)
        return out
    pmap = {round(s["t"], 6): s for s in pred}
    sq = n = 0
    sq2 = n2 = 0
    for s in res["samples"]:
        t = round(s["t"], 6)
        if t not in pmap:
            continue
        for mp, op in zip(pmap[t]["particles"], s["particles"]):
            for k in range(2):
                d = mp["pos"][k] - op["pos"][k]
                sq += d * d
                n += 1
                if t <= 2.0:
                    sq2 += d * d
                    n2 += 1
    r = math.sqrt(sq / n) / L if n else float("nan")
    r2 = math.sqrt(sq2 / n2) / L if n2 else float("nan")
    out.update({"rmse_L": round(r, 4), "rmse_L_t<=2": round(r2, 4), "bar": BAR,
                "pass": bool(r <= BAR)})
    return out


if __name__ == "__main__":
    repo = sys.argv[1]
    cmd = sys.argv[2] if len(sys.argv) > 2 else "list"
    if cmd == "list":
        for rp in sorted(glob.glob(os.path.join(repo, "requests", "*", "*", "lab-vernier", "*.json"))):
            parts = rp.split(os.sep)
            rid = "/".join(parts[-4:-1]) + "/" + parts[-1][:-5]
            req = load(rp)
            ok, why = in_domain(req["setup"])
            if ok and len(req["setup"]["particles"]) >= 2:
                print(rid, len(req["setup"]["particles"]), req["setup"]["duration"],
                      "".join(p["species"] for p in req["setup"]["particles"]), req["account"])
    else:
        predict = load_predict(repo)
        for rid in sys.argv[3:]:
            print(json.dumps(score(repo, predict, rid)))
