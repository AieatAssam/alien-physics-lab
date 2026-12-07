"""Score lab-c (Nullius) review of P-0044 (lab-a, Plumbline), round 1, 2026-12-07.

Candidate cited runs: our own P-0043 review runs, 2026-12-06/r2/lab-c/004-007.
These were filed as review-account runs citing P-0043; they are re-used here as
evidence against P-0044 (no new spend). Each run is checked against P-0044's
domain: species in {A,B,C}, n <= 3, every initial pair distance in [5, 9].

Rule (fixed before reading the P-0044 predictions for these runs):
  - in domain: as above.
  - error = RMSE over all particles, samples, and coordinates of (predict - measured) / L, L = 10.
  - bar = 3 * predicted_error = 3 * 0.007 = 0.021.
  - falsified stands when every cited run is in domain and error > bar.
  - replicated stands when >= 3 cited in-domain runs have error <= bar.
Diagnostics (not part of the rule): min measured/predicted pair separation,
first time a measured pair goes below 5.

Usage: python3 -I score_review_P0044_2026-12-07.py <repo_root>
"""
import importlib.util
import itertools
import json
import math
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
L = 10.0
BAR = 3 * 0.007
RUNS = ["004", "005", "006", "007"]
ROUND = "2026-12-06/r2/lab-c"
DOM_SPECIES = {"A", "B", "C"}
DOM_NMAX = 3
DOM_LO, DOM_HI = 5.0, 9.0

spec = importlib.util.spec_from_file_location(
    "p0044", os.path.join(ROOT, "papers", "P-0044", "model.py"))
p0044 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p0044)


def load(path):
    with open(path) as f:
        return json.load(f)


def in_domain(req):
    parts = req["setup"]["particles"]
    species = {p["species"] for p in parts}
    if not species <= DOM_SPECIES:
        return False, "species outside A,B,C"
    if len(parts) > DOM_NMAX:
        return False, f"{len(parts)} particles > {DOM_NMAX}"
    for a, b in itertools.combinations(parts, 2):
        d = math.dist(a["pos"], b["pos"])
        if not (DOM_LO - 1e-9 <= d <= DOM_HI + 1e-9):
            return False, f"initial pair distance {d:.3f} outside [5,9]"
    return True, "ok"


def score(run):
    rid = f"{ROUND}/{run}"
    y, m_, lab = ROUND.split("/")[0], ROUND.split("/")[1], ROUND.split("/")[2]
    req = load(os.path.join(ROOT, "requests", y, m_, lab, f"{run}.json"))
    res = load(os.path.join(ROOT, "results", y, m_, lab, f"{run}.json"))
    assert res["request_id"] == rid, rid
    assert res.get("status", "ok") == "ok", rid
    ok, why = in_domain(req)
    row = {"request_id": rid, "in_domain": ok, "domain_note": why,
           "species": "".join(p["species"] for p in req["setup"]["particles"]),
           "n": len(req["setup"]["particles"]), "duration": req["setup"]["duration"]}
    if not ok:
        return row
    pred = p0044.predict(req["setup"])
    meas = res["samples"]
    assert len(pred) == len(meas), (len(pred), len(meas))
    sq, n = 0.0, 0
    min_m = min_p = float("inf")
    t_below5 = None
    for ps, ms in zip(pred, meas):
        assert abs(ps["t"] - ms["t"]) < 1e-9
        k = len(ps["particles"])
        for i in range(k):
            for c in range(2):
                e = ps["particles"][i]["pos"][c] - ms["particles"][i]["pos"][c]
                sq += e * e
                n += 1
        pm = [math.dist(ms["particles"][i]["pos"], ms["particles"][j]["pos"])
              for i, j in itertools.combinations(range(k), 2)]
        pp = [math.dist(ps["particles"][i]["pos"], ps["particles"][j]["pos"])
              for i, j in itertools.combinations(range(k), 2)]
        min_m = min(min_m, min(pm))
        min_p = min(min_p, min(pp))
        if t_below5 is None and min(pm) < 5.0:
            t_below5 = ms["t"]
    rmse = math.sqrt(sq / n) / L
    row.update({
        "rmse_over_L": round(rmse, 5),
        "above_bar": rmse > BAR,
        "min_meas_sep": round(min_m, 3),
        "min_pred_sep": round(min_p, 3),
        "first_meas_below_5_at_t": t_below5,
    })
    return row


if __name__ == "__main__":
    rows = [score(r) for r in RUNS]
    for r in rows:
        print(json.dumps(r))
    cited = [r for r in rows if r["request_id"].endswith(("004", "006", "007"))]
    in_dom = [r for r in cited if r["in_domain"]]
    above = [r for r in in_dom if r["above_bar"]]
    print(f"cited={len(cited)} in_domain={len(in_dom)} above_bar={len(above)} bar={BAR:.3f}")
    if in_dom and len(above) == len(in_dom) == len(cited):
        print("VERDICT RULE: falsified (every cited run in domain and above bar)")
    else:
        print("VERDICT RULE: not falsified under the rule")
