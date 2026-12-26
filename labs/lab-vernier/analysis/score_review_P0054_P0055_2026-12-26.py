"""Vernier review scorer for P-0054 (lab-a, single free particle) and P-0055 (lab-keystone, pair-sum law).

Usage (read-only on the repo; run with -I so no local module shadows stdlib):
  python3 -I score_review_P0054_P0055_2026-12-26.py list
  python3 -I score_review_P0054_P0055_2026-12-26.py score <paper_id> <request_id>...

list   : every lab-vernier request with a result, its features, and whether it is in domain for P-0054 / P-0055.
score  : replays the paper's own predict() on the request setup and reports RMSE/L (pooled over samples,
         particles and coordinates, divided by L = 10), over the whole run and over the window t <= w.
         In-domain check follows the claim domain (species, max_particles, every initial pair separation in r_range).

Bars used by the review rules: replicated if >= 3 cited in-domain runs have error <= 3 * predicted_error;
falsified only if every cited run is in domain and has error > 3 * predicted_error.
"""
import glob
import importlib.util
import json
import math
import os
import sys

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
L = 10.0
LAB = "lab-vernier"

PAPERS = {
    "P-0054": {"dir": "papers/P-0054", "domain": {"species": ["B", "C"], "r_range": [0.0, 14.15], "max_particles": 1},
               "pred_err": 0.008, "cites": ["2026-12-26/r1/lab-a/010", "2026-12-26/r1/lab-a/011"]},
    "P-0055": {"dir": "papers/P-0055", "domain": {"species": ["A", "B", "C"], "r_range": [3.5, 9.0], "max_particles": 4},
               "pred_err": 0.12, "cites": None},
}


def load_json(p):
    with open(p) as f:
        return json.load(f)


def paper_evidence(pid):
    """Request ids cited by the paper's claim.json (its own evidence; not citable by us)."""
    c = load_json(os.path.join(REPO, PAPERS[pid]["dir"], "claim.json"))
    ids = set()
    for cl in c["claims"]:
        ids.update(cl.get("evidence", []))
    return ids


def load_predict(pid):
    path = os.path.join(REPO, PAPERS[pid]["dir"], "model.py")
    spec = importlib.util.spec_from_file_location("model_" + pid.replace("-", "_"), path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.predict


def in_domain(setup, dom):
    parts = setup["particles"]
    if len(parts) > dom["max_particles"]:
        return False, "too many particles"
    for p in parts:
        if p["species"] not in dom["species"]:
            return False, "species " + p["species"]
    lo, hi = dom["r_range"]
    for i in range(len(parts)):
        for j in range(i + 1, len(parts)):
            r = math.dist(parts[i]["pos"], parts[j]["pos"])
            if not (lo - 1e-9 <= r <= hi + 1e-9):
                return False, "pair sep %.3f outside r_range" % r
    return True, "ok"


def load_run(rid):
    _, rnd, lab, num = rid.split("/")
    date = rid.split("/")[0]
    req = load_json(os.path.join(REPO, "requests", date, rnd, lab, num + ".json"))
    res = load_json(os.path.join(REPO, "results", date, rnd, lab, num + ".json"))
    return req, res


def min_sep_measured(samples):
    m = 1e9
    for s in samples:
        ps = s["particles"]
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                m = min(m, math.dist(ps[i]["pos"], ps[j]["pos"]))
    return m


def score(pid, rid):
    req, res = load_run(rid)
    if res.get("status") != "ok":
        return {"rid": rid, "error": "result status " + str(res.get("status"))}
    setup = req["setup"]
    ok, why = in_domain(setup, PAPERS[pid]["domain"])
    predict = load_predict(pid)
    pred = predict(setup)
    pmap = {round(s["t"], 6): s for s in pred}
    sq_all, n_all, sq_w, n_w = 0.0, 0, 0.0, 0
    worst_t, worst = 0.0, 0.0
    w = 2.0
    for s in res["samples"]:
        t = round(s["t"], 6)
        if t not in pmap:
            continue
        for mp, op in zip(pmap[t]["particles"], s["particles"]):
            for k in range(2):
                d = mp["pos"][k] - op["pos"][k]
                sq_all += d * d
                n_all += 1
                if t <= w:
                    sq_w += d * d
                    n_w += 1
                if abs(d) > worst:
                    worst, worst_t = abs(d), t
    rmse_all = math.sqrt(sq_all / n_all) / L if n_all else float("nan")
    rmse_w = math.sqrt(sq_w / n_w) / L if n_w else float("nan")
    return {
        "rid": rid, "in_domain": ok, "why": why, "in_paper_evidence": rid in paper_evidence(pid),
        "n": len(setup["particles"]), "T": setup["duration"], "species": "".join(p["species"] for p in setup["particles"]),
        "min_init_sep": round(min(math.dist(a["pos"], b["pos"]) for i, a in enumerate(setup["particles"])
                                  for b in setup["particles"][i + 1:]) if len(setup["particles"]) > 1 else float("nan"), 3),
        "min_meas_sep": round(min_sep_measured(res["samples"]), 3),
        "rmse_L_whole": round(rmse_all, 4), "rmse_L_t<=2": round(rmse_w, 4),
        "3x_pred_bar": 3 * PAPERS[pid]["pred_err"], "pass_3x_whole": rmse_all <= 3 * PAPERS[pid]["pred_err"],
    }


def list_runs():
    rows = []
    for rp in sorted(glob.glob(os.path.join(REPO, "results", "*", "r*", LAB, "*.json"))):
        parts = rp.split(os.sep)
        date, rnd, num = parts[-4], parts[-3], os.path.splitext(parts[-1])[0]
        rid = "%s/%s/%s/%s" % (date, rnd, LAB, num)
        req, res = load_run(rid)
        setup = req["setup"]
        feat = {"rid": rid, "acct": req.get("account"), "n": len(setup["particles"]),
                "sp": "".join(p["species"] for p in setup["particles"]), "T": setup["duration"],
                "status": res["status"]}
        if len(setup["particles"]) > 1:
            feat["min_init_sep"] = round(min(math.dist(a["pos"], b["pos"]) for i, a in enumerate(setup["particles"])
                                             for b in setup["particles"][i + 1:]), 3)
        ev = {}
        for pid in PAPERS:
            ok, _ = in_domain(setup, PAPERS[pid]["domain"])
            ev[pid] = {"in_dom": ok, "cited": rid in paper_evidence(pid)}
        feat["paper"] = ev
        rows.append(feat)
    return rows


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "list":
        for r in list_runs():
            print(json.dumps(r))
    elif len(sys.argv) >= 4 and sys.argv[1] == "score":
        pid = sys.argv[2]
        for rid in sys.argv[3:]:
            print(json.dumps(score(pid, rid)))
    else:
        print(__doc__)
