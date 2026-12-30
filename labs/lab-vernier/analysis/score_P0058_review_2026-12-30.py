"""Score lab-vernier single-particle runs against a paper's predict() (P-0058 review, 2026-12-30).

usage: python3 -I score_P0058_review_2026-12-30.py <repo> <paper_dir> <request_id>...
Error = pooled RMSE over (sample, coord) of tracker positions vs predict(), divided by L = 10.
Domain check: 1 particle, species in claim list, max_particles 1.
Reads only requests/ and results/ of lab-vernier and the paper's model.py. Writes nothing.
"""
import json, math, os, sys

L = 10.0
repo, pdir = sys.argv[1], sys.argv[2]
rids = sys.argv[3:]
ns = {}
exec(compile(open(os.path.join(pdir, "model.py")).read(), "model.py", "exec"), ns)
claim = json.load(open(os.path.join(pdir, "claim.json")))["claims"][0]
dom = claim["domain"]
bar = 3 * claim["predicted_error"]

for rid in rids:
    date, rnd, lab, n = rid.split("/")
    req = json.load(open(os.path.join(repo, "requests", date, rnd, lab, n + ".json")))
    res = json.load(open(os.path.join(repo, "results", date, rnd, lab, n + ".json")))
    setup = req["setup"]
    parts = setup["particles"]
    in_dom = (len(parts) <= dom["max_particles"]
              and all(p["species"] in dom["species"] for p in parts))
    pred = ns["predict"](setup)
    pm = {}
    for s in pred:
        pm[round(s["t"], 9)] = s["particles"]
    se, cnt, worst_t = 0.0, 0, 0.0
    for s in res["samples"]:
        key = round(s["t"], 9)
        if key not in pm:
            continue
        for obs, exp in zip(s["particles"], pm[key]):
            for k in range(2):
                d = obs["pos"][k] - exp["pos"][k]
                se += d * d
                cnt += 1
    err = math.sqrt(se / cnt) / L if cnt else float("nan")
    verdict = "PASS(<=bar)" if err <= bar else "FAIL(>bar)"
    print(f"{rid} n={len(parts)} sp={[p['species'] for p in parts]} vel={[p['vel'] for p in parts]} "
          f"T={setup['duration']} dt={setup['sample_dt']} in_dom={in_dom} RMSE/L={err:.4f} "
          f"bar={bar:.3f} {verdict}")
