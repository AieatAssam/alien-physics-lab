"""Score 2026-12-18 r3 tail-test runs (A-C and B-C at rest, sep >10) against the flat-tail pair law.
Uses triple_additivity_2026-12-13.py (run, load, rmse_upto) loaded by path. Run: python3 -I score_tail_r3_2026-12-19.py"""
import importlib.util, math
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", f"{ROOT}/labs/lab-a/analysis/triple_additivity_2026-12-13.py")
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
for rid in ["2026-12-18/r3/lab-a/001", "2026-12-18/r3/lab-a/002", "2026-12-18/r3/lab-a/003", "2026-12-18/r3/lab-a/004"]:
    req, meas = ta.load(rid)
    law = ta.run(req)
    n = len(req["setup"]["particles"])
    seps = [math.dist(law[t][0], law[t][1]) for t in law]
    row = " ".join(f"t<={w}:{ta.rmse_upto(law, meas, range(n), w):.4f}" for w in [5, 10, 15, 20, 25, 30])
    print(rid, [p["species"] for p in req["setup"]["particles"]], f"law sep {min(seps):.2f}-{max(seps):.2f}", row)
