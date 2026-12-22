"""Lab-a, round 2 (2026-12-22). Score round-1 runs 2026-12-22/r1/lab-a/001-006.
001, 002: pre-registered mixed pre-contact runs, window t<=3.5, bars hold<=0.012, fail>0.03, lab-a pair-sum law.
003-006: review runs of P-0050, scored with P-0050 model.py (paper bar 3 x 0.1 = 0.3).
Judged RMSE/L = sqrt(sum sq coord diff / count) / L over common sample times.
Run: python3 -I score_round2_2026-12-22.py  (reads only the repo)"""
import importlib.util, json, math, os, sys

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
LAB_AN = os.path.join(ROOT, "labs/lab-a/analysis")
L = 10.0


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ta = load_module("ta", os.path.join(LAB_AN, "triple_additivity_2026-12-13.py"))
p50 = load_module("p50", os.path.join(ROOT, "papers/P-0050/model.py"))


def meas_of(rid):
    lab_dir, rnd, lab, n = rid.split("/")[0], rid.split("/")[1], rid.split("/")[2], rid.split("/")[3]
    req = json.load(open(os.path.join(ROOT, "requests", lab_dir, rnd, lab, n + ".json")))
    res = json.load(open(os.path.join(ROOT, "results", lab_dir, rnd, lab, n + ".json")))
    return req, res


def rmse_p50(req, res, window=None):
    pred = p50.predict(req["setup"])
    meas = {round(s["t"], 6): s["particles"] for s in res["samples"]}
    s = c = 0.0
    for ps in pred:
        t = round(ps["t"], 6)
        if t not in meas or (window is not None and t > window + 1e-9):
            continue
        for a, b in zip(ps["particles"], meas[t]):
            s += (a["pos"][0] - b["pos"][0]) ** 2 + (a["pos"][1] - b["pos"][1]) ** 2
            c += 2
    return math.sqrt(s / c) / L if c else float("nan")


print("(1) pre-registered runs, lab-a pair-sum law (window t<=3.5)")
for n in ["001", "002"]:
    rid = f"2026-12-22/r1/lab-a/{n}"
    req, meas = ta.load(rid)
    law = ta.run(req)
    k = len(req["setup"]["particles"])
    err = ta.rmse_upto(law, meas, range(k), 3.5)
    v = "HOLDS" if err <= 0.012 else ("FAILS" if err > 0.03 else "inconclusive")
    print(f"  {rid} N={k} species={[p['species'] for p in req['setup']['particles']]} RMSE/L={err:.4f} -> {v}")

print("(2) review runs, scored with P-0050 model.py (bar 0.3 = 3 x 0.1), full T 30")
for n in ["003", "004", "005", "006"]:
    rid = f"2026-12-22/r1/lab-a/{n}"
    req, res = meas_of(rid)
    err = rmse_p50(req, res)
    err_t10 = rmse_p50(req, res, window=10.0)
    minsep = min(
        math.dist(a["pos"], b["pos"]) for s in res["samples"]
        for i, a in enumerate(s["particles"]) for b in s["particles"][i + 1:]
    )
    v = "within 0.3" if err <= 0.3 else "above 0.3"
    print(f"  {rid} N={len(req['setup']['particles'])} species={''.join(p['species'] for p in req['setup']['particles'])} "
          f"RMSE/L={err:.4f} (t<=10: {err_t10:.4f}) min measured sep={minsep:.2f} -> {v}")
