"""Windowed RMSE/L for cited runs against P-0055 predict(); domain check on initial geometry.
Usage: python3 -B -I window_bounds_2026-12-29.py
"""
import importlib.util, json, math
REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p55", REPO + "/papers/P-0055/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

RIDS = [f"2026-12-28/r3/lab-keystone/{k:03d}" for k in range(1, 11)]
RIDS += ["2026-12-28/r1/lab-keystone/001"]
RIDS += [f"2026-12-25/r3/lab-keystone/{k:03d}" for k in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)]

def in_domain(setup):
    p = setup["particles"]
    if not (1 <= len(p) <= 4): return False
    if any(q["species"] not in "ABC" for q in p): return False
    for i in range(len(p)):
        for j in range(i+1, len(p)):
            d = math.dist(p[i]["pos"], p[j]["pos"])
            if not (3.5 <= d <= 9.0): return False
    return True

def window_err(pred, meas, T):
    se = n = 0
    for a, b in zip(pred, meas):
        if a["t"] > T + 1e-9: continue
        for pa, pb in zip(a["particles"], b["particles"]):
            se += (pa["pos"][0]-pb["pos"][0])**2 + (pa["pos"][1]-pb["pos"][1])**2; n += 1
    return math.sqrt(se/n)/10.0 if n else float("nan")

print(f"{'rid':32s} dom  N  T_end  e<=2   e<=5   e<=10  e<=20  e<=30")
for rid in RIDS:
    req = json.load(open(f"{REPO}/requests/{rid}.json"))
    res = json.load(open(f"{REPO}/results/{rid}.json"))
    setup = req["setup"]
    dom = in_domain(setup)
    try:
        pred = m.predict(setup)
    except ValueError as e:
        print(rid, "REFUSED", e); continue
    meas = res["samples"]
    T_end = meas[-1]["t"]
    e = [window_err(pred, meas, T) for T in (2, 5, 10, 20, 30)]
    print(f"{rid:32s} {str(dom):5s} {len(setup['particles'])}  {T_end:5.1f}  " + "  ".join(f"{x:.4f}" for x in e))
