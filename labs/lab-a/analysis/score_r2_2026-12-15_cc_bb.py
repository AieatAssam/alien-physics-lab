"""Score 2026-12-15/r2/lab-a 005-010 (C-C r0 8, B-B r0 6, C-C r0 6; circular mirrored, T30)
against the N-body K-table pair law (integrator from labs/lab-a/analysis/triple_additivity_2026-12-13.py).
Pre-registered reading: RMSE/L <= 0.02 at T30 in both repeats = holds moving; both > 0.03 = fails; else not claimed.
Run: python3 -I score_r2_2026-12-15_cc_bb.py"""
import importlib.util, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", os.path.join(ROOT, "labs/lab-a/analysis/triple_additivity_2026-12-13.py"))
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)

def score(rid):
    req, meas = ta.load(rid)
    law = ta.run(req)
    n = len(req["setup"]["particles"])
    out = [f"t<={w}:{ta.rmse_upto(law, meas, range(n), w):.4f}" for w in [5, 10, 15, 20, 25, 30]]
    seps = [math.dist(p[0], p[1]) for p in law.values()] if n == 2 else []
    msep = [math.dist(mm[0], mm[1]) for mm in meas.values()] if n == 2 else []
    s = f"sep(law) {min(seps):.2f}-{max(seps):.2f}  sep(meas) {min(msep):.2f}-{max(msep):.2f}" if seps else ""
    print(rid, " ".join(out), "|", s)

for rid in ["2026-12-15/r2/lab-a/%03d" % i for i in range(5, 11)]:
    score(rid)
