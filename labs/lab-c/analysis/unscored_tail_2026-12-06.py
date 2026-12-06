"""Diagnostic only (not pre-registered): error of the P-0036 law over the UNSCORED tail of each long run,
and the law's and the measured min pair separation. Usage: python3 -I unscored_tail_2026-12-06.py <repo> <prereg>"""
import importlib.util, json, math, os, sys
repo, prereg_path = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("prereg", prereg_path)
pr = importlib.util.module_from_spec(spec); spec.loader.exec_module(pr)
src = os.path.join(repo, "labs/lab-c/analysis/prereg_long_moving_2026-12-06.py")
ns = {"__file__": src}; sys.argv = [sys.argv[0], repo, prereg_path]
exec(compile(open(src).read().split("out = {}")[0], src, "exec"), ns)
for d in ns["DESIGNS"]:
    res = json.load(open(os.path.join(repo, "results/2026-12-06/r1/lab-c", d["id"] + ".json")))
    law, msep = pr.rk4_run(d["pos"], d["vel"], d["sp"], True, T=5.0, dt=0.05)
    lm = {round(s["t"], 6): s["pos"] for s in law}
    tend = ns["window_end"](law, None)
    se = n = 0; minmeas = 9e9; tmin = None
    for s in res["samples"]:
        t = round(s["t"], 6)
        if t <= tend + 1e-9 or t not in lm: continue
        ps = s["particles"]
        for p in ps:
            for k in range(2):
                se += (p["pos"][k] - lm[t][p["id"]][k]) ** 2; n += 1
        if len(ps) > 1:
            m = min(math.dist(ps[i]["pos"], ps[j]["pos"]) for i in range(len(ps)) for j in range(i+1, len(ps)))
            if m < minmeas: minmeas, tmin = m, t
    if n:
        print(f"{d['id']} window_end={tend:.2f} tail RMSE/L law={math.sqrt(se/n)/10:.4f} measured min sep in tail={minmeas:.3f} at t={tmin} law full-run min sep={msep:.3f}")
