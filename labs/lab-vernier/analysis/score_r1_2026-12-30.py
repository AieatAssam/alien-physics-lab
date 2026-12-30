"""Scores 2026-12-30/r1/lab-vernier 001-004 (A-B and B-A pair at rest, pre-contact and contact geometry).
Compares: (a) 001 vs 2026-12-28/r3/004 (same geometry; reproducibility), (b) 002 vs 001 with species swapped
(A/B symmetry), (c) each run vs the frozen charge-mass model (pre-contact window ends at the model's contact time).
Measurement only; no bar was set before results. Run: python3 -I score_r1_2026-12-30.py <repo>
"""
import importlib.util
import json
import math
import os
import sys

repo = sys.argv[1]
L = 10.0
spec = importlib.util.spec_from_file_location("cm", os.path.join(repo, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cm)


def load(rid):
    res = json.load(open(os.path.join(repo, "results", rid.split("/", 1)[0] + "/" + rid.split("/", 1)[1] + ".json")))
    req = json.load(open(os.path.join(repo, "requests", rid.split("/", 1)[0] + "/" + rid.split("/", 1)[1] + ".json")))
    return req, res


def sep_series(res):
    out = []
    for s in res["samples"]:
        p = s["particles"]
        out.append((s["t"], math.hypot(p[1]["pos"][0] - p[0]["pos"][0], p[1]["pos"][1] - p[0]["pos"][1])))
    return out


def model_run(req):
    return cm.predict(req["setup"])


def pooled_rmse(res, pred, t_end):
    se, n = 0.0, 0
    pm = {round(s["t"], 9): s for s in pred}
    for s in res["samples"]:
        t = round(s["t"], 9)
        if t > t_end + 1e-12 or t not in pm:
            continue
        for a, b in zip(s["particles"], pm[t]["particles"]):
            for k in range(2):
                se += (a["pos"][k] - b["particles"][0 if False else 0]["pos"][k] if False else a["pos"][k] - pm[t]["particles"][a["id"]]["pos"][k]) ** 2
                n += 1
    return math.sqrt(se / n) / L if n else float("nan"), n


def contact_time(pred):
    for s in pred:
        p = s["particles"]
        if math.hypot(p[1]["pos"][0] - p[0]["pos"][0], p[1]["pos"][1] - p[0]["pos"][1]) < 0.3:
            return s["t"]
    return None


rids = ["2026-12-30/r1/lab-vernier/%03d" % i for i in range(1, 5)]
runs = {r: load(r) for r in rids}
ref = load("2026-12-28/r3/lab-vernier/004")

print("(a) 001 vs 2026-12-28 r3/004 (same geometry), sep(t) at shared times:")
s1 = dict((round(t, 4), d) for t, d in sep_series(runs[rids[0]][1]))
sr = dict((round(t, 4), d) for t, d in sep_series(ref[1]))
for t in [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]:
    k = round(t, 4)
    a = s1.get(k)
    b = sr.get(k)
    if a is not None and b is not None:
        print("  t=%.2f  001 %.3f   ref %.3f" % (t, a, b))
print("  ref request:", ref[0]["setup"]["particles"], ref[0]["setup"]["duration"], ref[0]["setup"]["sample_dt"])

print("(b) 002 (B left, A right) vs 001 (A left, B right): separation at matching times")
s2 = dict((round(t, 4), d) for t, d in sep_series(runs[rids[1]][1]))
for t in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]:
    k = round(t, 4)
    print("  t=%.2f  001 %.3f   002 %.3f" % (t, s1.get(k, float('nan')), s2.get(k, float('nan'))))

print("(c) each run vs frozen charge-mass model")
for r in rids:
    req, res = runs[r]
    pred = model_run(req)
    tc = contact_time(pred)
    tend = tc if tc is not None else req["setup"]["duration"]
    rm_win, n_win = pooled_rmse(res, pred, tend)
    rm_all, n_all = pooled_rmse(res, pred, req["setup"]["duration"])
    sep_min = min(d for _, d in sep_series(res))
    print("  %s  T=%.1f  frozen contact t=%s  window RMSE/L %.4f (n=%d)  whole-run RMSE/L %.4f  raw min sep %.3f" % (
        r, req["setup"]["duration"], "none" if tc is None else "%.2f" % tc, rm_win, n_win, rm_all, sep_min))
    print("     separation (run) vs (frozen) at t= 0.5,1.0,2.0,3.0:")
    sd = dict((round(t, 4), d) for t, d in sep_series(res))
    pd = dict((round(p["t"], 4), math.hypot(p["particles"][1]["pos"][0] - p["particles"][0]["pos"][0], p["particles"][1]["pos"][1] - p["particles"][0]["pos"][1])) for p in pred)
    for t in [0.5, 1.0, 2.0, 3.0]:
        k = round(t, 4)
        if k in sd and k in pd:
            print("       t=%.1f  run %.3f  frozen %.3f" % (t, sd[k], pd[k]))
