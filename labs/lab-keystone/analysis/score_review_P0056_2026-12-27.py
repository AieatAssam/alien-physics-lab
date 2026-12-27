"""Score lab-keystone's four P-0056 review runs (2026-12-27/r2/lab-keystone/001-004).
Metric: RMSE/L over tracker positions, full run, against P-0056 predict(). L = 10.
Pre-registered bar: 3 x predicted_error (0.008) = 0.024. Replicated if >= 3 of 4 pass; falsified if all 4 fail.
Run: python3 -B -I score_review_P0056_2026-12-27.py
"""
import importlib.util, json, math, os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
L = 10.0
BAR = 3 * 0.008

def load_model(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

def load(p):
    with open(p) as f:
        return json.load(f)

def rmse(pred, meas):
    pm = {round(s["t"], 6): s for s in pred}
    se, n = 0.0, 0
    for s in meas:
        t = round(s["t"], 6)
        if t not in pm:
            continue
        for a, b in zip(s["particles"], pm[t]["particles"]):
            dx = a["pos"][0] - b["pos"][0]
            dy = a["pos"][1] - b["pos"][1]
            se += dx * dx + dy * dy
            n += 1
    return math.sqrt(se / (2 * n)) / L if n else float("nan")

def max_gap(pred, meas):
    pm = {round(s["t"], 6): s for s in pred}
    worst = (0.0, None)
    for s in meas:
        t = round(s["t"], 6)
        if t in pm:
            d = math.dist(s["particles"][0]["pos"], pm[t]["particles"][0]["pos"])
            if d > worst[0]:
                worst = (d, t)
    return worst

if __name__ == "__main__":
    m = load_model(os.path.join(ROOT, "papers/P-0056/model.py"), "p0056")
    ids = ["001", "002", "003", "004"]
    passes = 0
    for k in ids:
        rid = f"2026-12-27/r2/lab-keystone/{k}"
        req = load(os.path.join(ROOT, "requests/2026-12-27/r2/lab-keystone", k + ".json"))
        res = load(os.path.join(ROOT, "results/2026-12-27/r2/lab-keystone", k + ".json"))
        setup = req["setup"]
        p0 = setup["particles"][0]
        in_dom = (len(setup["particles"]) == 1 and p0["species"] in ("A", "B", "C"))
        pred = m.predict(setup)
        e = rmse(pred, res["samples"])
        gap = max_gap(pred, res["samples"])
        ok = e <= BAR
        passes += ok
        print(f"{rid}  spec={p0['species']} N={len(setup['particles'])} T={setup['duration']} "
              f"in_domain={in_dom} RMSE/L={e:.4f} bar={BAR:.3f} pass={ok} "
              f"max_gap={gap[0]:.3f} at t={gap[1]} status={res.get('status','ok')} events={len(res.get('events',[]))}")
    print(f"pass count {passes} of {len(ids)}; verdict rule: replicated if >=3, falsified if 0")
