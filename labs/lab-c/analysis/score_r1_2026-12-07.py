"""Score 2026-12-07/r1/lab-c/001-007 against the pre-registered clamped-K predictions.

Pre-registered rule (research 001-006): scored on the pre-contact window (measured sep >= 0.5
until the first measured sep < 0.5). Pass per run: RMSE/L <= 0.010. Full-run RMSE is diagnostic.
007 (review, C-C closing) is scored against P-0044 predict() on its pre-contact window; the
full-run error is reported too.

Usage: python3 -I score_r1_2026-12-07.py <repo_root>
"""
import importlib.util
import itertools
import json
import math
import os
import sys

ROOT = sys.argv[1]
L = 10.0
ANA = os.path.join(ROOT, "labs/lab-c/analysis")


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


fit = load("fit", os.path.join(ANA, "fit_subfive_AB_2026-12-07.py"))
p0044 = load("p0044", os.path.join(ROOT, "papers/P-0044/model.py"))
K = fit.make_K(1.0, 0.0)


def clamp_traj(setup):
    parts = setup["particles"]
    sp = [p["species"] for p in parts]
    pos = [tuple(p["pos"]) for p in parts]
    vel = [tuple(p["vel"]) for p in parts]
    dt = setup["sample_dt"]
    n = int(round(setup["duration"] / dt))
    t = 0.0
    out = [(0.0, [list(p) for p in pos])]
    for i in range(1, n + 1):
        target = round(i * dt, 9)
        while t < target - 1e-12:
            h = min(0.002, target - t)
            pos, vel = fit.step(pos, vel, sp, K, h)
            t += h
        out.append((target, [list(p) for p in pos]))
    return out


def score(nnn, lab_dir, pred_fn):
    req = json.load(open(os.path.join(ROOT, "requests/2026-12-07/r1/lab-c", nnn + ".json")))
    res = json.load(open(os.path.join(ROOT, "results/2026-12-07/r1/lab-c", nnn + ".json")))
    pred = pred_fn(req["setup"])
    sq_all = n_all = sq_pre = n_pre = 0
    t05 = None
    min_meas = (1e9, None)
    pre_open = True
    for (tp, pp), ms in zip(pred, res["samples"]):
        k = len(ms["particles"])
        pm = [math.dist(ms["particles"][i]["pos"], ms["particles"][j]["pos"])
              for i, j in itertools.combinations(range(k), 2)]
        m = min(pm)
        if m < min_meas[0]:
            min_meas = (m, ms["t"])
        if t05 is None and m < 0.5:
            t05 = ms["t"]
            pre_open = False
        for i in range(k):
            for c in range(2):
                e = pp[i][c] - ms["particles"][i]["pos"][c]
                sq_all += e * e
                n_all += 1
                if pre_open:
                    sq_pre += e * e
                    n_pre += 1
    return {
        "run": nnn,
        "n_samples": len(res["samples"]),
        "rmse_pre_contact_over_L": round(math.sqrt(sq_pre / n_pre) / L, 5) if n_pre else None,
        "rmse_full_over_L": round(math.sqrt(sq_all / n_all) / L, 5),
        "meas_min_sep": round(min_meas[0], 3), "meas_t_of_min": min_meas[1],
        "meas_first_below_0.5_at_t": t05,
        "n_pre_samples": n_pre // (2 * len(req["setup"]["particles"])),
    }


def p44(setup):
    pr = p0044.predict(setup)
    return [(s["t"], [list(p["pos"]) for p in s["particles"]]) for s in pr]


out = []
for n in ["001", "002", "003", "004", "005", "006"]:
    out.append(score(n, ANA, clamp_traj))
out.append(score("007", ANA, p44))
for r in out:
    print(json.dumps(r))
