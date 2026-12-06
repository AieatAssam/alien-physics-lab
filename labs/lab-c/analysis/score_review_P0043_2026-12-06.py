"""Score lab-c review of P-0043 (lab-a, Plumbline), round 3, 2026-12-06.

Cited runs: 2026-12-06/r2/lab-c/004-007 (review account, cites_paper P-0043).
Rule (fixed before reading these results; see NOTEBOOK.md plan step 2):
  - in domain: species in {A, B}, n <= 4, every initial pairwise distance in [5, 9].
  - error = RMSE over all particles and samples of (predict - measured) / L, L = 10.
  - bar = 3 * predicted_error = 3 * 0.007 = 0.021.
  - run "passes" if error <= bar; "fails" if error > bar.
Also reported (diagnostic, not part of the rule): the min measured and predicted
pair separation over the run, and the RMSE/L restricted to the window before the
first pair separation falls below 5 (the edge P-0043 disclaims).

Usage: python3 -I score_review_P0043_2026-12-06.py <repo_root>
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
DATE_ROUND = "2026-12-06/r2/lab-c"

spec = importlib.util.spec_from_file_location(
    "p0043", os.path.join(ROOT, "papers", "P-0043", "model.py"))
p0043 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p0043)


def load(path):
    with open(path) as f:
        return json.load(f)


def in_domain(req):
    parts = req["setup"]["particles"]
    species = {p["species"] for p in parts}
    if not species <= {"A", "B"}:
        return False, "species outside A,B"
    if len(parts) > 4:
        return False, "more than 4 particles"
    for a, b in itertools.combinations(parts, 2):
        d = math.dist(a["pos"], b["pos"])
        if not (5.0 - 1e-9 <= d <= 9.0 + 1e-9):
            return False, f"initial pair distance {d:.3f} outside [5,9]"
    return True, "ok"


def score(run):
    rid = f"{DATE_ROUND}/{run}"
    req = load(os.path.join(ROOT, "requests", DATE_ROUND.split("/")[0],
                            DATE_ROUND.split("/")[1], DATE_ROUND.split("/")[2], f"{run}.json"))
    res = load(os.path.join(ROOT, "results", DATE_ROUND.split("/")[0],
                            DATE_ROUND.split("/")[1], DATE_ROUND.split("/")[2], f"{run}.json"))
    assert res["status"] == "ok" and res["request_id"] == rid, rid
    ok, why = in_domain(req)
    pred = p0043.predict(req["setup"])
    meas = res["samples"]
    assert len(pred) == len(meas), (len(pred), len(meas))

    sq, n = 0.0, 0
    min_meas = min_pred = float("inf")
    t_first_below5 = None
    sq_pre, n_pre = 0.0, 0
    for ps, ms in zip(pred, meas):
        assert abs(ps["t"] - ms["t"]) < 1e-9
        np_ = len(ps["particles"])
        for i in range(np_):
            for k in range(2):
                e = ps["particles"][i]["pos"][k] - ms["particles"][i]["pos"][k]
                sq += e * e
                n += 1
        # pair separations
        pairs_m = [math.dist(ms["particles"][i]["pos"], ms["particles"][j]["pos"])
                   for i, j in itertools.combinations(range(np_), 2)]
        pairs_p = [math.dist(ps["particles"][i]["pos"], ps["particles"][j]["pos"])
                   for i, j in itertools.combinations(range(np_), 2)]
        min_meas = min(min_meas, min(pairs_m))
        min_pred = min(min_pred, min(pairs_p))
        if t_first_below5 is None and min(pairs_m) < 5.0:
            t_first_below5 = ms["t"]
        if t_first_below5 is None:
            for i in range(np_):
                for k in range(2):
                    e = ps["particles"][i]["pos"][k] - ms["particles"][i]["pos"][k]
                    sq_pre += e * e
                    n_pre += 1
    rmse_L = math.sqrt(sq / n) / L
    rmse_pre = math.sqrt(sq_pre / n_pre) / L if n_pre else float("nan")
    return {
        "request_id": rid,
        "in_domain": ok,
        "domain_note": why,
        "duration": req["setup"]["duration"],
        "n_particles": len(req["setup"]["particles"]),
        "species": "".join(p["species"] for p in req["setup"]["particles"]),
        "rmse_over_L": round(rmse_L, 5),
        "pass_bar_0.021": rmse_L <= BAR,
        "min_meas_sep": round(min_meas, 3),
        "min_pred_sep": round(min_pred, 3),
        "t_first_meas_below_5": t_first_below5,
        "rmse_over_L_before_below5": round(rmse_pre, 5) if n_pre else None,
        "cost": res["cost"],
    }


if __name__ == "__main__":
    out = [score(r) for r in RUNS]
    for o in out:
        print(json.dumps(o))
    n_in = sum(o["in_domain"] for o in out)
    n_pass = sum(o["pass_bar_0.021"] for o in out if o["in_domain"])
    n_fail = sum((not o["pass_bar_0.021"]) for o in out if o["in_domain"])
    print(f"in_domain={n_in}/4  pass={n_pass}  fail={n_fail}  bar={BAR:.3f}")
    if n_fail == len(out) and n_in == len(out):
        print("VERDICT RULE: falsified (every cited run in domain and above bar)")
    elif n_pass >= 3:
        print("VERDICT RULE: replicated (>=3 in-domain runs within bar)")
    else:
        print("VERDICT RULE: mixed -> narrowed/inconclusive, see per-run detail")
