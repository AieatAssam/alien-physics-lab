"""Lab-a, round 3 (2026-12-22): score round-2 runs 2026-12-22/r2/lab-a/001-006 with the lab-a pair-sum law.
Pre-registered windows/bars (hold <= 0.012, fail > 0.03).
001 (repeat grant design, N=5, window 3.5), 002 (C-C below 5, window 3.5), 003 (A-A at 4.5, window 3.0),
004 (B-B at 4.0, window 3.0), 005 (N=5 full T10), 006 (N=8 pre-contact, window 1.5).
Run: python3 -I score_round2b_2026-12-22.py  (reads the repo only; the law module lives in labs/lab-a/analysis)"""
import importlib.util, math, os, json

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", os.path.join(ROOT, "labs/lab-a/analysis/triple_additivity_2026-12-13.py"))
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)

PLAN = {"001": 3.5, "002": 3.5, "003": 3.0, "004": 3.0, "005": 10.0, "006": 1.5}
for n, w in PLAN.items():
    rid = f"2026-12-22/r2/lab-a/{n}"
    req, meas = ta.load(rid)
    law = ta.run(req)
    k = len(req["setup"]["particles"])
    err = ta.rmse_upto(law, meas, range(k), w)
    res = json.load(open(os.path.join(ROOT, f"results/2026-12-22/r2/lab-a/{n}.json")))
    minsep = min(math.dist(a["pos"], b["pos"]) for s in res["samples"]
                 for i, a in enumerate(s["particles"]) for b in s["particles"][i + 1:])
    v = "HOLDS" if err <= 0.012 else ("FAILS" if err > 0.03 else "inconclusive")
    sp = "".join(p["species"] for p in req["setup"]["particles"])
    print(f"{rid} N={k} species={sp} window={w} RMSE/L={err:.4f} min_meas_sep={minsep:.2f} -> {v}")
