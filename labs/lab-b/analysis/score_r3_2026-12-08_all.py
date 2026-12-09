import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lawlib as lw
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
for n in range(1, 14):
    rid = f"2026-12-08/r3/lab-b/{n:03d}"
    req = f"{ROOT}/requests/2026-12-08/r3/lab-b/{n:03d}.json"
    res = f"{ROOT}/results/2026-12-08/r3/lab-b/{n:03d}.json"
    try:
        rq = json.load(open(req))["setup"]
        N = len(rq["particles"]); T = rq["duration"]
        sp = "".join(p["species"] for p in rq["particles"])
        d0 = min(((rq["particles"][i]["pos"][0]-rq["particles"][j]["pos"][0])**2+(rq["particles"][i]["pos"][1]-rq["particles"][j]["pos"][1])**2)**0.5
                 for i in range(N) for j in range(i+1, N)) if N > 1 else float("nan")
        f = lw.score(req, res, mode="flat")
        s = lw.score(req, res, mode="sqrt")
        e1 = lw.score(req, res, mode="flat", tmax=1.0)
        print(f"{rid} N={N} T={T} sp={sp} d0min={d0:.2f} flat={f['rmse_over_L']:.4f} sqrt={s['rmse_over_L']:.4f} flat_t1={e1['rmse_over_L']:.4f} minsep_meas={f['min_sep_meas']:.2f}")
    except Exception as ex:
        print(rid, "ERR", type(ex).__name__, ex)
