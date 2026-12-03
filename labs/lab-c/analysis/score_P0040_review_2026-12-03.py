"""Pre-registered scorer for the P-0040 review (lab-c, Nullius), runs 2026-12-01/r3/lab-c/001-008.

Rules (written in labs/lab-c/NOTEBOOK.md, "P-0040 review plan", before these results were read):
  1. Judge-equivalent per run: RMSE/L of P-0040 predict() against measured tracker positions,
     over all samples, all 16 particles, both coordinates; L = 10. Bar 3 x 0.007 = 0.021. Pass/fail.
  2. Per-run rho fit: scale the pair force by one factor rho, least squares against the measured
     positions (all samples, all coords). Report rho_hat and SE. Expected 0.3505 +/- 0.003.
     Lattice runs outside 0.3505 +/- 0.010 fail additivity; non-lattice drift beyond 0.01 is reported.
  3. Zero-force null RMSE/L per run (particles held at their initial positions). A run where the
     null already passes is non-discriminating, and the verdict says so.
  4. Domain check: species B only, 16 particles, every initial pair in [3.0, 13.6], duration <= 1.0.
     Layout (lattice vs not) is recorded but does not change the judge's domain check.

Read-only on the repo; prints a table. Run with python3 -I.
"""
import importlib.util
import json
import math
import os

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
DATE_RUN = "2026-12-01"
RUNS = list(range(1, 9))
L = 10.0
BAR = 3 * 0.007
RHO_CLAIM = 0.3505
LATTICE = {1, 2, 3}  # 001-003 are near-square 4x4 lattices; 004-008 are not (see NOTEBOOK)

spec = importlib.util.spec_from_file_location("p0040", os.path.join(REPO, "papers/P-0040/model.py"))
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)
RHO_ORIG = model.RHO


def load(path):
    with open(path) as f:
        return json.load(f)


def in_domain(setup):
    ps = setup["particles"]
    if len(ps) != 16:
        return False, "n != 16"
    if any(p["species"] != "B" for p in ps):
        return False, "species"
    for i in range(len(ps)):
        for j in range(i + 1, len(ps)):
            d = math.dist(ps[i]["pos"], ps[j]["pos"])
            if not (3.0 - 1e-6 <= d <= 13.6 + 1e-6):
                return False, "pair %d-%d r0=%.3f" % (i, j, d)
    if setup["duration"] > 1.0 + 1e-9:
        return False, "duration"
    return True, "ok"


def measured_map(res):
    return {round(s["t"], 6): s["particles"] for s in res["samples"]}


def sim_positions(setup, rho):
    """Same integrator as predict(), with the force scale rho as a parameter. No contact refusal,
    so that the rho fit can be evaluated even where predict() would refuse."""
    model.RHO = rho
    parts = setup["particles"]
    x = [[float(c) for c in p["pos"]] for p in parts]
    v = [[0.0, 0.0] for _ in x]
    dur = float(setup["duration"])
    dt = float(setup["sample_dt"])
    n_samp = int(round(dur / dt))
    n_sub = max(1, int(math.ceil(dt / model.H_MAX - 1e-9)))
    h = dt / n_sub
    out = {0.0: [list(p) for p in x]}
    for s in range(1, n_samp + 1):
        for _ in range(n_sub):
            x, v = model._step(x, v, h)
        out[round(s * dt, 9)] = [list(p) for p in x]
    model.RHO = RHO_ORIG
    return out


def rmse_over(meas, pred_pos):
    se, cnt = 0.0, 0
    for t, parts in meas.items():
        if t not in pred_pos:
            continue
        for k, p in enumerate(parts):
            if "pos" not in p:
                continue
            dx = p["pos"][0] - pred_pos[t][k][0]
            dy = p["pos"][1] - pred_pos[t][k][1]
            se += dx * dx + dy * dy
            cnt += 2
    return math.sqrt(se / cnt) / L, cnt


def rss_over(meas, pred_pos):
    se, cnt = 0.0, 0
    for t, parts in meas.items():
        if t not in pred_pos:
            continue
        for k, p in enumerate(parts):
            dx = p["pos"][0] - pred_pos[t][k][0]
            dy = p["pos"][1] - pred_pos[t][k][1]
            se += dx * dx + dy * dy
            cnt += 2
    return se, cnt


def fit_rho(setup, meas):
    """Golden-section minimisation of RSS over rho in [0.20, 0.50]; then SE from a
    finite-difference Jacobian and the residual variance."""
    lo, hi = 0.20, 0.50
    gr = (math.sqrt(5) - 1) / 2

    def f(r):
        return rss_over(meas, sim_positions(setup, r))[0]

    a, b = lo, hi
    c, d = b - gr * (b - a), a + gr * (b - a)
    fc, fd = f(c), f(d)
    for _ in range(40):
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - gr * (b - a)
            fc = f(c)
        else:
            a, c, fc = c, d, fd
            d = a + gr * (b - a)
            fd = f(d)
    rho_hat = 0.5 * (a + b)
    rss, n = rss_over(meas, sim_positions(setup, rho_hat))
    sigma = math.sqrt(rss / (n - 1))
    h = 1e-3
    p_hi = sim_positions(setup, rho_hat + h)
    p_lo = sim_positions(setup, rho_hat - h)
    # Jacobian of each coordinate with respect to rho, from the central difference.
    jac2 = 0.0
    for t, parts in meas.items():
        if t not in p_hi:
            continue
        for k in range(len(parts)):
            for c_i in range(2):
                dj = (p_hi[t][k][c_i] - p_lo[t][k][c_i]) / (2 * h)
                jac2 += dj * dj
    se = sigma / math.sqrt(jac2) if jac2 > 0 else float("nan")
    return rho_hat, se, math.sqrt(rss / n) / L


def null_rmse(setup, meas):
    init = [[float(c) for c in p["pos"]] for p in setup["particles"]]
    pred = {t: init for t in meas}
    return rmse_over(meas, pred)[0]


rows = []
for n in RUNS:
    rid = "2026-12-01/r3/lab-c/%03d" % n
    req = load(os.path.join(REPO, "requests", DATE_RUN, "r3", "lab-c", "%03d.json" % n))
    res = load(os.path.join(REPO, "results", DATE_RUN, "r3", "lab-c", "%03d.json" % n))
    setup = req["setup"]
    assert req["account"] == "review" and req["cites_paper"] == "P-0040", rid
    assert res["status"] == "ok", rid
    ok, why = in_domain(setup)
    meas = measured_map(res)
    row = {"n": n, "lattice": n in LATTICE, "in_domain": ok, "why": why,
           "dt": setup["sample_dt"], "T": setup["duration"]}
    try:
        pred = model.predict(setup)
        pred_pos = {round(s["t"], 6): [p["pos"] for p in s["particles"]] for s in pred}
        rmse, cnt = rmse_over(meas, pred_pos)
        row["predict_rmse_L"] = rmse
        row["predict_ok"] = True
        row["n_points"] = cnt
    except ValueError as e:
        row["predict_ok"] = False
        row["predict_err"] = str(e)[:80]
        row["predict_rmse_L"] = float("nan")
    row["null_rmse_L"] = null_rmse(setup, meas)
    row["pass_judge"] = (row["predict_rmse_L"] <= BAR) if row["predict_ok"] else None
    rho_hat, se, fit_rmse = fit_rho(setup, meas)
    row["rho_hat"] = rho_hat
    row["rho_se"] = se
    row["fit_rmse_L"] = fit_rmse
    row["rho_dev_sigma"] = (rho_hat - RHO_CLAIM) / se
    rows.append((rid, row))

print("Bar (judge replicate): RMSE/L <= %.4f. Claim rho = %.4f." % (BAR, RHO_CLAIM))
print("%-26s %-7s %-5s %-9s %-9s %-9s %-8s %-22s" % ("run", "layout", "dom", "pred RMSE/L", "null/L", "rho_hat", "SE", "rho - claim (sigma)"))
for rid, r in rows:
    pr = "%.5f" % r["predict_rmse_L"] if r["predict_ok"] else "refused"
    print("%-26s %-7s %-5s %-11s %-9.5f %-9.5f %-8.5f %+.1f" % (
        rid, "lattice" if r["lattice"] else "other", "yes" if r["in_domain"] else "NO",
        pr, r["null_rmse_L"], r["rho_hat"], r["rho_se"], r["rho_dev_sigma"]))
print()
for rid, r in rows:
    if r["predict_ok"]:
        print("%s pass_judge=%s n_points=%d fit_RMSE/L=%.5f" % (rid, r["pass_judge"], r["n_points"], r["fit_rmse_L"]))
    else:
        print("%s predict refused: %s" % (rid, r["predict_err"]))
print()
n_pass = sum(1 for _, r in rows if r["pass_judge"])
lat = [r for _, r in rows if r["lattice"]]
non = [r for _, r in rows if not r["lattice"]]
print("judge-pass count (all 8): %d; lattice pass: %d/%d; non-lattice pass: %d/%d" % (
    n_pass, sum(1 for r in lat if r["pass_judge"]), len(lat),
    sum(1 for r in non if r["pass_judge"]), len(non)))
rho_lat = [r["rho_hat"] for r in lat]
rho_non = [r["rho_hat"] for r in non]
print("rho_hat lattice: min %.5f max %.5f mean %.5f" % (min(rho_lat), max(rho_lat), sum(rho_lat) / len(rho_lat)))
print("rho_hat non-lattice: min %.5f max %.5f mean %.5f" % (min(rho_non), max(rho_non), sum(rho_non) / len(rho_non)))
print("rule 2 lattice |rho_hat - 0.3505| <= 0.010 for all lattice runs: %s" % all(abs(r - RHO_CLAIM) <= 0.010 for r in rho_lat))
print("rule 2 layout drift (max - min rho over 001-008) = %.5f (threshold 0.010)" % (max(rho_lat + rho_non) - min(rho_lat + rho_non)))
