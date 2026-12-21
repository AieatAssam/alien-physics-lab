"""Score lab-c's own ok runs against P-0050 and P-0051 predictors (review prep, 2026-12-21).

Usage: python3 -I review_P0050_P0051_2026-12-21.py <repo_root>

For each ok result of lab-c (any date/round), and each paper:
  - in-domain flag (species, particle count, every initial pairwise distance in r_range)
  - RMSE/L of predicted vs observed positions (pooled over sample, particle, coordinate; L = 10),
    matched by sample index and particle id. Predicted is run on the request setup.
"""
import glob
import importlib.util
import json
import math
import os
import sys

ROOT = sys.argv[1]
L = 10.0

PAPERS = {
    "P-0050": {
        "species": {"A", "B", "C"},
        "r_range": (5.0, 9.0),
        "max_particles": 4,
        "predicted_error": 0.1,
    },
    "P-0051": {
        "species": {"A", "C"},
        "r_range": (1.5, 7.0),
        "max_particles": 2,
        "predicted_error": 0.03,
    },
}


def load_model(pid):
    path = os.path.join(ROOT, "papers", pid, "model.py")
    spec = importlib.util.spec_from_file_location("m_" + pid.replace("-", "_"), path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def in_domain(setup, dom):
    parts = setup["particles"]
    if len(parts) > dom["max_particles"]:
        return False
    if any(p["species"] not in dom["species"] for p in parts):
        return False
    lo, hi = dom["r_range"]
    for i in range(len(parts)):
        for j in range(i + 1, len(parts)):
            r = math.dist(parts[i]["pos"], parts[j]["pos"])
            if not (lo - 1e-9 <= r <= hi + 1e-9):
                return False
    return True


def rmse_over_L(pred_samples, obs_samples):
    se, n = 0.0, 0
    for ps, os_ in zip(pred_samples, obs_samples):
        pmap = {p["id"]: p["pos"] for p in ps["particles"]}
        for o in os_["particles"]:
            if o["id"] not in pmap:
                continue
            px, py = pmap[o["id"]]
            ox, oy = o["pos"]
            se += (px - ox) ** 2 + (py - oy) ** 2
            n += 2
    if n == 0:
        return None
    return math.sqrt(se / n) / L


def main():
    models = {pid: load_model(pid) for pid in PAPERS}
    rows = []
    for rpath in sorted(glob.glob(os.path.join(ROOT, "results", "*", "r*", "lab-c", "*.json"))):
        res = json.load(open(rpath))
        if res.get("status") != "ok":
            continue
        rid = res["request_id"]
        date, rnd, lab, num = rid.split("/")
        reqp = os.path.join(ROOT, "requests", date, rnd, lab, num + ".json")
        if not os.path.exists(reqp):
            continue
        req = json.load(open(reqp))
        setup = req["setup"]
        obs = res["samples"]
        row = {"id": rid, "n": len(setup["particles"]), "T": setup["duration"],
               "species": "".join(sorted(p["species"] for p in setup["particles"])),
               "account": req.get("account")}
        for pid, dom in PAPERS.items():
            row[pid + "_in"] = in_domain(setup, dom)
            try:
                pred = models[pid].predict(setup)
                row[pid + "_err"] = rmse_over_L(pred, obs)
            except Exception as e:  # refusal or crash
                row[pid + "_err"] = None
                row[pid + "_exc"] = type(e).__name__ + ": " + str(e)[:80]
        rows.append(row)

    for pid, dom in PAPERS.items():
        thr = 3 * dom["predicted_error"]
        inn = [r for r in rows if r[pid + "_in"] and r[pid + "_err"] is not None]
        print(f"== {pid} domain runs: {len(inn)} of {len(rows)} ok lab-c runs; 3x predicted_error = {thr}")
        for r in sorted(inn, key=lambda r: -r[pid + "_err"]):
            print(f"  {r['id']:28s} N={r['n']} T={r['T']:5.1f} sp={r['species']:5s} err={r[pid + '_err']:.4f}"
                  f"{'  >thr' if r[pid + '_err'] > thr else ''}")
        exc = [r for r in rows if r[pid + "_in"] and pid + "_exc" in r]
        for r in exc:
            print("  EXC", r["id"], r[pid + "_exc"])
        print()


if __name__ == "__main__":
    main()
