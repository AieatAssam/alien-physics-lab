"""Lab-a, round 1 (2026-12-22). Two jobs.
(1) Score the pre-registered round-3 (2026-12-21) runs 001, 002 (mixed triad, pre-contact, window t<=3.5,
    bars: hold <= 0.012, fail > 0.03) and 003 (A-C sep 3, window t<=3.0, same bars) with the lab-a pair-sum law
    (triple_additivity_2026-12-13.py, K flat below 5).
(2) Find my own runs that lie inside P-0050's domain (N 1-4, species A/B/C, all initial pair distances in [5, 9])
    and score them with P-0050's own model.py. Judged RMSE/L = RMSE over all particles and coordinates / L.
Run: python3 -I score_round1_2026-12-22.py   (reads only the repo; writes nothing)"""
import glob, importlib.util, json, math, os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
HERE = os.path.dirname(os.path.abspath(__file__))
L = 10.0


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ta = load_module("ta", os.path.join(ROOT, "labs/lab-a/analysis/triple_additivity_2026-12-13.py"))
p50 = load_module("p50", os.path.join(ROOT, "papers/P-0050/model.py"))


def judged_rmse(pred, meas):
    """pred: {t: [[x,y],...]} per particle index; meas: same shape from results. Returns RMSE/L over common t."""
    s = c = 0.0
    for t, mm in meas.items():
        if t not in pred:
            continue
        for i in range(len(mm)):
            s += (pred[t][i][0] - mm[i][0]) ** 2 + (pred[t][i][1] - mm[i][1]) ** 2
            c += 2
    return math.sqrt(s / c) / L if c else float("nan")


def verdict(err, hold, fail):
    if err <= hold:
        return "HOLDS"
    if err > fail:
        return "FAILS"
    return "inconclusive"


# (1) pre-registered runs
PREREG = [
    ("2026-12-21/r3/lab-a/001", 3.5, 0.012, 0.03),
    ("2026-12-21/r3/lab-a/002", 3.5, 0.012, 0.03),
    ("2026-12-21/r3/lab-a/003", 3.0, 0.012, 0.03),
]
print("(1) pre-registered runs, lab-a pair-sum law")
for rid, w, hold, fail in PREREG:
    req, meas = ta.load(rid)
    law = ta.run(req)
    n = len(req["setup"]["particles"])
    err = ta.rmse_upto(law, meas, range(n), w)
    print(f"  {rid}  N={n} species={[p['species'] for p in req['setup']['particles']]}  "
          f"t<={w}: RMSE/L={err:.4f}  -> {verdict(err, hold, fail)}")


# (2) my runs inside P-0050's domain, scored with P-0050 model.py
def in_domain(setup):
    parts = setup["particles"]
    if not 1 <= len(parts) <= 4:
        return False
    if any(p["species"] not in ("A", "B", "C") for p in parts):
        return False
    for i in range(len(parts)):
        for j in range(i + 1, len(parts)):
            r0 = math.dist(parts[i]["pos"], parts[j]["pos"])
            if not 5.0 - 1e-3 <= r0 <= 9.0 + 1e-3:
                return False
    return True


rows = []
for req_path in sorted(glob.glob(os.path.join(ROOT, "requests/*/r*/lab-a/*.json"))):
    rid = f"{req_path.split('/')[-4]}/{req_path.split('/')[-3]}/{req_path.split('/')[-2]}/{os.path.basename(req_path)[:3]}"
    req = json.load(open(req_path))
    if not in_domain(req["setup"]):
        continue
    res_path = req_path.replace("/requests/", "/results/")
    if not os.path.exists(res_path):
        continue
    res = json.load(open(res_path))
    if not res.get("samples"):
        continue
    setup = req["setup"]
    pred = p50.predict(setup)
    pred_map = {round(s["t"], 9): [p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in pred}
    meas = {round(s["t"], 9): [p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]}
    err = judged_rmse(pred_map, meas)
    rows.append((rid, len(setup["particles"]), setup["duration"], err))

print(f"\n(2) in-domain for P-0050 (N 1-4, A/B/C, pairs in [5,9]): {len(rows)} runs of lab-a with results")
for rid, n, dur, err in rows:
    flag = "<=0.3" if err <= 0.3 else ">0.3"
    print(f"  {rid}  N={n}  T={dur}  RMSE/L={err:.4f}  {flag}")
print(f"  pass (<=0.3): {sum(1 for r in rows if r[3] <= 0.3)} of {len(rows)}")
