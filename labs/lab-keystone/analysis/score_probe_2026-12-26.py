"""Score the 2026-12-25 r3 low-r probe (lab-keystone 001-010) against P-0052 predict() with domain guards lifted.
Usage: python3 -B -I score_probe_2026-12-26.py <repo_root>
"""
import sys, json, math, importlib.util, os

root = sys.argv[1]
spec = importlib.util.spec_from_file_location("p52", os.path.join(root, "papers/P-0052/model.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.DOM_LO, m.DOM_HI, m.N_MAX = 0.0, 1e9, 99  # lift guards for the probe only
L = 10.0

def load(p):
    return json.load(open(p))

def rmse_over(pred, meas, tmax=None):
    se, n = 0.0, 0
    for ps, ms in zip(pred, meas):
        if tmax is not None and ps["t"] > tmax + 1e-9:
            break
        for a, b in zip(ps["particles"], ms["particles"]):
            se += (a["pos"][0] - b["pos"][0]) ** 2 + (a["pos"][1] - b["pos"][1]) ** 2
            n += 1
    return math.sqrt(se / (2 * n)) / L if n else float("nan")

def min_sep(meas):
    best, bt = 1e9, None
    for s in meas:
        ps = s["particles"]
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                d = math.dist(ps[i]["pos"], ps[j]["pos"])
                if d < best:
                    best, bt = d, s["t"]
    return best, bt

def first_below(meas, thr):
    for s in meas:
        ps = s["particles"]
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                if math.dist(ps[i]["pos"], ps[j]["pos"]) < thr:
                    return s["t"]
    return None

out = []
for k in range(1, 11):
    rid = f"2026-12-25/r3/lab-keystone/{k:03d}"
    req = load(os.path.join(root, "requests", rid.replace("/lab-keystone/", "/lab-keystone/") ) if False else os.path.join(root, "requests", "2026-12-25/r3/lab-keystone", f"{k:03d}.json"))
    res = load(os.path.join(root, "results", "2026-12-25/r3/lab-keystone", f"{k:03d}.json"))
    setup = req["setup"]
    sp = "".join(sorted(p["species"] for p in setup["particles"]))
    pred = m.predict(setup)
    meas = res["samples"]
    mins, tmin = min_sep(meas)
    row = dict(
        req=k, species=sp, r0=round(math.dist(setup["particles"][0]["pos"], setup["particles"][1]["pos"]), 3),
        min_sep_meas=round(mins, 3), t_min=tmin,
        first_below_2p5=first_below(meas, 2.5),
        rmse_full=round(rmse_over(pred, meas), 4),
        rmse_t2=round(rmse_over(pred, meas, 2.0), 4),
        clean=mins >= 2.5, n_samp=len(meas), cost=res.get("cost"),
    )
    out.append(row)
    print(json.dumps(row))
