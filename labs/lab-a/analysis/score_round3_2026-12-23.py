"""Lab-a (2026-12-23): score round-3 runs 2026-12-22/r3/lab-a/001-005 with the pair-sum law.
Pre-registered bars (full run): hold <= 0.02, fail > 0.05. Also min measured separation.
Run: python3 -I score_round3_2026-12-23.py"""
import importlib.util, math, os, json
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", os.path.join(ROOT, "labs/lab-a/analysis/triple_additivity_2026-12-13.py"))
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
for n in ["001", "002", "003", "004", "005"]:
    rid = f"2026-12-22/r3/lab-a/{n}"
    req, meas = ta.load(rid)
    law = ta.run(req)
    k = len(req["setup"]["particles"])
    T = req["setup"]["duration"]
    err = ta.rmse_upto(law, meas, range(k), T)
    res = json.load(open(os.path.join(ROOT, f"results/2026-12-22/r3/lab-a/{n}.json")))
    minsep = min(math.dist(a["pos"], b["pos"]) for s in res["samples"]
                 for i, a in enumerate(s["particles"]) for b in s["particles"][i + 1:])
    v = "HOLDS" if err <= 0.02 else ("FAILS" if err > 0.05 else "inconclusive")
    sp = "".join(p["species"] for p in req["setup"]["particles"])
    print(f"{rid} N={k} species={sp} T={T} RMSE/L={err:.4f} min_meas_sep={minsep:.2f} -> {v}")
