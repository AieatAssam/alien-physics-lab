"""Pre-registered scorer for the P-0042 review (lab-c, Nullius), requests 2026-12-04/r2/lab-c/001-008.

Written before any round-2 result existed. Edge probes at the claim's r_range ends (0.95 and 1.05), T 0.3.
Rules:
  1. Domain (claim's own fields): exactly 2 particles, both species B, both at rest, initial separation within
     [0.95, 1.05] (1e-3 tolerance), duration <= 0.3. Out-of-domain runs are reported and not counted.
  2. Judged RMSE/L per run: RMSE of P-0042 predict() against measured tracker positions, over all samples,
     both particles, both coordinates; divided by L = 10. Bar 3 x 0.007 = 0.021. Pass if <= bar.
  3. Zero-force null RMSE/L per run (particles held at initial positions). A run with null below the bar is
     non-discriminating for attraction and is reported as such.
  4. Verdict (per the review rule): replicated if >= 3 cited in-domain runs pass; falsified only if every
     cited in-domain run fails; otherwise narrowed/inconclusive as the comment states.
  5. Edge K check (extra, not a judged criterion): per-run K-hat from a grid fit of the relative separation
     (projected on the initial direction) against the P-0042 ODE. Pooled edge K-hat compared with 3.86 and
     with the paper's 3.84 +/- 0.02. Reported, not used for the pass/fail verdict.

Usage: python3 -I score_P0042_review_2026-12-04.py  (reads results/2026-12-04/r2/lab-c, read-only)
"""
import importlib.util
import json
import math
import os
import statistics

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
REQ = os.path.join(REPO, "out/requests/2026-12-04/r2/lab-c")
RES = os.path.join(REPO, "results/2026-12-04/r2/lab-c")
L = 10.0
BAR = 3 * 0.007
R_LO, R_HI, TOL = 0.95, 1.05, 1e-3
T_MAX = 0.3
RUNS = list(range(1, 9))

spec = importlib.util.spec_from_file_location("p0042", os.path.join(REPO, "papers/P-0042/model.py"))
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)


def load(path):
    with open(path) as f:
        return json.load(f)


def in_domain(setup):
    ps = setup["particles"]
    if len(ps) != 2:
        return False, "n=%d" % len(ps)
    if any(p["species"] != "B" for p in ps):
        return False, "species"
    if any(float(c) != 0.0 for p in ps for c in p["vel"]):
        return False, "velocity"
    d = math.dist(ps[0]["pos"], ps[1]["pos"])
    if not (R_LO - TOL <= d <= R_HI + TOL):
        return False, "r0=%.4f" % d
    if setup["duration"] > T_MAX + 1e-9:
        return False, "duration"
    return True, "ok"


def measured_by_t(res):
    """t -> {particle id: position}, so predicted and measured particles are matched by id."""
    return {round(s["t"], 9): {q["id"]: q["pos"] for q in s["particles"]} for s in res["samples"]}


def rmse_over(pred_samples, meas):
    sq, n = 0.0, 0
    for smp in pred_samples:
        t = round(smp["t"], 9)
        if t not in meas:
            continue
        for q in smp["particles"]:
            mp = meas[t][q["id"]]
            for a, b in zip(q["pos"], mp):
                sq += (a - b) ** 2
                n += 1
    return math.sqrt(sq / n) / L


def null_samples(setup, res):
    p0 = setup["particles"][0]["pos"]
    p1 = setup["particles"][1]["pos"]
    return [{"t": s["t"], "particles": [{"id": 0, "pos": p0}, {"id": 1, "pos": p1}]} for s in res["samples"]]


def fit_K(setup, res, grid=None):
    """Grid fit of K on the projected relative separation. d(t) = p1 - p0, e = unit initial direction."""
    p0, p1 = setup["particles"][0]["pos"], setup["particles"][1]["pos"]
    r0 = math.dist(p0, p1)
    ex, ey = (p1[0] - p0[0]) / r0, (p1[1] - p0[1]) / r0
    ts, proj = [], []
    for s in res["samples"]:
        if s["t"] <= 0:
            continue
        q0, q1 = s["particles"][0]["pos"], s["particles"][1]["pos"]
        ts.append(s["t"])
        proj.append((q1[0] - q0[0]) * ex + (q1[1] - q0[1]) * ey)
    dt = setup["sample_dt"]
    best = None
    grid = grid or [3.0 + 0.002 * i for i in range(int(1.5 / 0.002) + 1)]
    for K in grid:
        model.K_CONST = K
        try:
            seps = model._separation_series(r0, ts)
        except ValueError:  # K too large: separation falls to the 0.3 floor inside the window; not a candidate
            continue
        rss = sum((a - b) ** 2 for a, b in zip(seps, proj))
        if best is None or rss < best[1]:
            best = (K, rss)
    model.K_CONST = 3.86
    n = len(ts)
    rms = math.sqrt(best[1] / n)
    return best[0], rms


def main():
    rows = []
    for n in RUNS:
        req = load(os.path.join(REQ, "%03d.json" % n))
        setup = req["setup"]
        ok, why = in_domain(setup)
        path = os.path.join(RES, "%03d.json" % n)
        if not os.path.exists(path):
            rows.append({"run": n, "status": "missing", "domain": ok})
            continue
        res = load(path)
        meas = measured_by_t(res)
        pred = model.predict(dict(setup))
        j = rmse_over(pred, meas)
        null = rmse_over(null_samples(setup, res), meas)
        K_hat, rms_fit = fit_K(setup, res)
        r0 = math.dist(setup["particles"][0]["pos"], setup["particles"][1]["pos"])
        rows.append({"run": n, "status": res.get("status"), "domain": ok, "why": why, "r0": r0,
                     "judged": j, "null": null, "pass": j <= BAR, "K_hat": K_hat, "K_rms": rms_fit})
    print("%3s %6s %8s %8s %8s %6s %7s %s" % ("run", "r0", "judged", "null", "pass", "K_hat", "K_rms", "domain"))
    for r in rows:
        if r.get("status") == "missing":
            print("%3d  (result missing)" % r["run"])
            continue
        print("%3d %6.3f %8.5f %8.5f %8s %6.3f %7.4f %s" % (r["run"], r["r0"], r["judged"], r["null"],
              r["pass"], r["K_hat"], r["K_rms"], r["why"]))
    counted = [r for r in rows if r.get("domain") and r.get("status") not in (None, "missing")]
    passes = sum(r["pass"] for r in counted)
    print("\nin-domain counted runs: %d, passing bar %.3f: %d" % (len(counted), BAR, passes))
    if counted:
        if passes >= 3:
            verdict = "replicated"
        elif all(not r["pass"] for r in counted):
            verdict = "falsified (all counted runs above bar)"
        else:
            verdict = "inconclusive (fewer than 3 pass)"
        print("verdict rule outcome:", verdict)
        for label, sel in (("r0 0.95", [r for r in counted if r["r0"] < 1.0]),
                           ("r0 1.05", [r for r in counted if r["r0"] > 1.0])):
            if sel:
                ks = [r["K_hat"] for r in sel]
                print("%s: K_hat per run %s, median %.3f" % (label, ", ".join("%.3f" % k for k in ks),
                                                             statistics.median(ks)))


if __name__ == "__main__":
    main()
