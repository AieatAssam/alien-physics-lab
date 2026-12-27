"""Score review runs for P-0054 and P-0056 (single particle) and P-0055 round-2 runs.
Metric: RMSE/L over tracker positions, full run, against a paper's predict(). L = 10.
Run: python3 -B -I score_review_P0054_2026-12-27.py
"""
import importlib.util, json, math, os, sys

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
L = 10.0

def load_model(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

def load(p):
    with open(p) as f:
        return json.load(f)

def rmse_over(pred_samples, meas_samples, tmax=None):
    pm = {round(s["t"], 6): s for s in pred_samples}
    se, n = 0.0, 0
    first_exceed = None
    for s in meas_samples:
        t = round(s["t"], 6)
        if tmax is not None and t > tmax + 1e-9:
            continue
        if t not in pm:
            continue
        for a, b in zip(s["particles"], pm[t]["particles"]):
            dx = a["pos"][0] - b["pos"][0]
            dy = a["pos"][1] - b["pos"][1]
            se += dx * dx + dy * dy
            n += 1
    return math.sqrt(se / (2 * n)) / L if n else float("nan")

def species_set(samples):
    return sorted({p["species"] for s in samples for p in s["particles"]})

def min_sep(samples):
    best = 1e9
    for s in samples:
        ps = s["particles"]
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                d = math.dist(ps[i]["pos"], ps[j]["pos"])
                best = min(best, d)
    return best

def score_paper(model_path, reqs, label):
    m = load_model(model_path, label.replace("-", "_"))
    print(f"\n== {label}  model={os.path.relpath(model_path, ROOT)}")
    print("req    spec  N  T     speed   RMSE/L full  RMSE/L t<=2  budget  events  species_seen  status")
    for rid in reqs:
        base = os.path.join(ROOT, "results", rid.split("/")[0], rid.split("/")[1], rid.split("/")[2], rid.split("/")[3] + ".json")
        req_path = os.path.join(ROOT, "requests", rid.split("/")[0], rid.split("/")[1], rid.split("/")[2], rid.split("/")[3] + ".json")
        if not os.path.exists(base):
            print(rid, "MISSING RESULT")
            continue
        res = load(base)
        req = load(req_path)
        setup = req["setup"]
        if "status" in res and res.get("status") != "ok":
            print(rid, "status", res.get("status"))
            continue
        try:
            pred = m.predict(setup)
        except Exception as e:
            print(rid, "PREDICT REFUSED:", repr(e))
            continue
        meas = res["samples"]
        full = rmse_over(pred, meas)
        early = rmse_over(pred, meas, tmax=2.0)
        p0 = setup["particles"][0]
        speed = math.hypot(*p0["vel"]) if len(setup["particles"]) == 1 else float("nan")
        spec = "".join(sorted({p["species"] for p in setup["particles"]}))
        print(f"{rid.split('/')[-1]}   {spec:4} {len(setup['particles'])}  {setup['duration']:<5} {speed:6.2f}  {full:10.4f}  {early:10.4f}  {res.get('budget_remaining')}  {len(res.get('events', []))}  {species_set(meas)}  {res.get('status','ok')}")

if __name__ == "__main__":
    p54 = os.path.join(ROOT, "papers/P-0054/model.py")
    p56 = os.path.join(ROOT, "papers/P-0056/model.py")
    reqs_r3 = [f"2026-12-26/r3/lab-keystone/{i:03d}" for i in range(1, 9)]
    score_paper(p54, reqs_r3, "P-0054")
    score_paper(p56, reqs_r3, "P-0056")
