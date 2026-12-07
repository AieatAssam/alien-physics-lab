# Score lab-b runs 2026-12-06/r3/lab-b/001-005 against P-0043 predict() (lab-a model).
import json, math, importlib.util, sys
REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p43", REPO + "/papers/P-0043/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
L = 10.0
for k in ["001", "002", "003", "004", "005"]:
    req = json.load(open(f"{REPO}/requests/2026-12-06/r3/lab-b/{k}.json"))
    res = json.load(open(f"{REPO}/results/2026-12-06/r3/lab-b/{k}.json"))
    setup = req["setup"]
    sp = [p["species"] for p in setup["particles"]]
    r0 = [math.dist(setup["particles"][i]["pos"], setup["particles"][j]["pos"])
          for i in range(len(sp)) for j in range(i + 1, len(sp))]
    try:
        pred = m.predict(setup); dom = "in"
    except ValueError as e:
        pred = None; dom = f"OUT({e})"
    # min measured pair separation
    minsep_meas = min(math.dist(s["particles"][i]["pos"], s["particles"][j]["pos"])
                      for s in res["samples"] for i in range(len(sp)) for j in range(i+1, len(sp)))
    if pred is None:
        print(k, dom); continue
    # RMSE over all particle coords at matched times
    pm = {round(s["t"], 6): s for s in pred}
    se, n = 0.0, 0
    per_t = []
    for s in res["samples"]:
        key = round(s["t"], 6)
        if key not in pm: continue
        for i, p in enumerate(s["particles"]):
            q = pm[key]["particles"][i]["pos"]
            d = [p["pos"][0] - q[0], p["pos"][1] - q[1]]
            se += d[0]**2 + d[1]**2; n += 2
    rmse = math.sqrt(se / n) / L if n else float("nan")
    print(f"{k} {dom} N={len(sp)} species={''.join(sp)} T={setup['duration']} dt={setup['sample_dt']} "
          f"r0_min={min(r0):.2f} r0_max={max(r0):.2f} min_meas_sep={minsep_meas:.2f} "
          f"matched_samples={n//(2*len(sp))} rmse/L={rmse:.5f} cost={res['cost']}")
