"""Pre-registered scorer for the P-0041 review (lab-c, Nullius), runs 2026-12-03/r1/lab-c/001-006.

Rules (labs/lab-c/NOTEBOOK.md, "P-0041 review plan", written before these results were read):
  1. Judge-equivalent per run: RMSE/L of P-0041 predict() against the measured tracker positions,
     over all samples, all particles, both coordinates; L = 10. Bar 3 x 0.007 = 0.021. Pass/fail.
  2. Verdict: replicated if at least 3 of the cited in-domain runs pass; falsified only if all cited
     in-domain runs fail; otherwise inconclusive / narrowed as stated in the review.
  3. Zero-force null RMSE/L per run (particles held at initial positions). A run whose null is below
     the bar is non-discriminating and is reported as such.
  4. Domain check (claim's own domain fields): species B only, 3 or 4 particles, every initial pair
     in [4.0, 7.1] (1e-3 tolerance), zero initial velocity, duration <= 3.0.
  5. predict() refusals (predicted pair separation <= 2.5) are recorded, not judged.

Read-only on the repo; prints a table. Run with python3 -I.
"""
import importlib.util
import json
import math
import os

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
DATE_RUN = "2026-12-03"
RUNS = list(range(1, 7))
LAYOUTS = {1: "square s4 T2", 2: "triangle s4 T2", 3: "square s5 T3",
           4: "triangle s5 T3", 5: "triangle s7.1 T3", 6: "square s4 T2 (rep)"}
L = 10.0
BAR = 3 * 0.007
R_LO, R_HI, TOL = 4.0, 7.1, 1e-3
N_OK = (3, 4)
T_MAX = 3.0

spec = importlib.util.spec_from_file_location("p0041", os.path.join(REPO, "papers/P-0041/model.py"))
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)


def load(path):
    with open(path) as f:
        return json.load(f)


def in_domain(setup):
    ps = setup["particles"]
    if not N_OK[0] <= len(ps) <= N_OK[1]:
        return False, "n=%d" % len(ps)
    if any(p["species"] != "B" for p in ps):
        return False, "species"
    if any(float(c) != 0.0 for p in ps for c in p["vel"]):
        return False, "velocity"
    for i in range(len(ps)):
        for j in range(i + 1, len(ps)):
            d = math.dist(ps[i]["pos"], ps[j]["pos"])
            if not (R_LO - TOL <= d <= R_HI + TOL):
                return False, "pair %d-%d r0=%.3f" % (i, j, d)
    if setup["duration"] > T_MAX + 1e-9:
        return False, "duration"
    return True, "ok"


def rmse_pos(meas_samples, pred_by_t, n_part):
    """RMSE/L over all samples present in both, all particles, both coordinates."""
    se, cnt = 0.0, 0
    for s in meas_samples:
        t = round(s["t"], 6)
        if t not in pred_by_t:
            continue
        for k, p in enumerate(s["particles"]):
            if "pos" not in p:
                continue
            q = pred_by_t[t][k]["pos"]
            dx = p["pos"][0] - q[0]
            dy = p["pos"][1] - q[1]
            se += dx * dx + dy * dy
            cnt += 2
    return math.sqrt(se / cnt) / L, cnt


def predicted_map(setup):
    """Run predict() exactly as the judge would. Returns (map or None, refusal reason or None)."""
    try:
        samples = model.predict(setup)
    except ValueError as e:
        return None, str(e)
    return {round(s["t"], 6): s["particles"] for s in samples}, None


def min_pair_sep(setup):
    """Minimum pair separation over the run, from the same integrator with no refusal check."""
    parts = setup["particles"]
    x = [[float(c) for c in p["pos"]] for p in parts]
    v = [[0.0, 0.0] for _ in x]
    dt = float(setup["sample_dt"])
    dur = float(setup["duration"])
    n_samp = int(round(dur / dt))
    n_sub = max(1, int(math.ceil(dt / model.H_MAX - 1e-9)))
    h = dt / n_sub
    m = min(math.dist(x[i], x[j]) for i in range(len(x)) for j in range(i + 1, len(x)))
    for _ in range(n_samp):
        for _ in range(n_sub):
            x, v = model._step(x, v, h)
            for i in range(len(x)):
                for j in range(i + 1, len(x)):
                    m = min(m, math.dist(x[i], x[j]))
    return m


def null_rmse(setup, meas_samples):
    init = [[float(c) for c in p["pos"]] for p in setup["particles"]]
    held = {round(s["t"], 6): [{"id": k, "pos": list(init[k])} for k in range(len(init))]
            for s in meas_samples}
    return rmse_pos(meas_samples, held, len(init))[0]


def main():
    print("Bar (judge replicate): RMSE/L <= %.4f. Claim: P-0041, predicted_error 0.007." % BAR)
    print("%-28s %-22s %-6s %-11s %-9s %-10s %-9s %s" % (
        "run", "layout", "dom", "pred RMSE/L", "null/L", "powered", "min sep", "verdict"))
    passes, fails, rows = 0, 0, []
    for n in RUNS:
        rid = "%s/r1/lab-c/%03d" % (DATE_RUN, n)
        req = load(os.path.join(REPO, "requests", DATE_RUN, "r1", "lab-c", "%03d.json" % n))
        res = load(os.path.join(REPO, "results", DATE_RUN, "r1", "lab-c", "%03d.json" % n))
        assert res["status"] == "ok", (rid, res.get("reason"))
        assert res["request_id"] == rid
        setup = {"particles": req["setup"]["particles"], "duration": req["setup"]["duration"],
                 "sample_dt": req["setup"]["sample_dt"]}
        n_part = len(setup["particles"])
        layout = LAYOUTS[n]
        dom, why = in_domain(setup)
        pmap, refusal = predicted_map(setup)
        if refusal is not None:
            print("%-28s %-22s %-6s REFUSED: %s" % (rid, layout, "yes" if dom else "no", refusal))
            rows.append((rid, None, None, refusal))
            fails += 0
            continue
        pred_rmse, cnt = rmse_pos(res["samples"], pmap, n_part)
        null = null_rmse(setup, res["samples"])
        mind = min_pair_sep(setup)
        powered = null > BAR
        judge_pass = dom and pred_rmse <= BAR
        if dom:
            if judge_pass:
                passes += 1
            else:
                fails += 1
        verdict = ("PASS" if judge_pass else "FAIL") + ("" if powered else " (non-discriminating)")
        print("%-28s %-22s %-6s %-11.5f %-9.5f %-10s %-9.3f %s" % (
            rid, layout, "yes" if dom else "no", pred_rmse, null,
            "yes" if powered else "no", mind, verdict + ("" if dom else " [out of domain: %s]" % why)))
        rows.append((rid, pred_rmse, null, verdict))
    print()
    print("in-domain judged pass: %d; in-domain fail: %d (cited in-domain runs: %d)" % (
        passes, fails, passes + fails))
    print("rule 2: replicated if passes >= 3 -> %s" % (passes >= 3))
    print("rule 2: falsified if all cited in-domain fail -> %s" % (passes == 0 and fails > 0))


if __name__ == "__main__":
    main()
