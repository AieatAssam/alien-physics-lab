"""Score 2026-12-14/r3/lab-a 001-004 (A-C moving r0 8; B-C moving r0 4) against the
K-table pair law (N-body integrator from labs/lab-a/analysis/triple_additivity_2026-12-13.py).
Pre-registered reading: RMSE/L <= 0.02 at T30 in both repeats = holds moving; both > 0.03 = fails.
Run: python3 -I score_round3_2026-12-14_ac_bc_2026-12-15.py"""
import importlib.util, json, math, os, sys
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", os.path.join(ROOT, "labs/lab-a/analysis/triple_additivity_2026-12-13.py"))
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)

def score(rid):
    req, meas = ta.load(rid)
    law = ta.run(req)
    n = len(req["setup"]["particles"])
    out = []
    for w in [5, 10, 15, 20, 25, 30]:
        out.append(f"t<={w}:{ta.rmse_upto(law, meas, range(n), w):.4f}")
    # per-particle max deviation and min/max pair separation over the run
    maxdev = 0.0; seps = []
    for t, mm in meas.items():
        if t in law:
            for i in range(n):
                maxdev = max(maxdev, math.dist(mm[i], law[t][i]))
    for t, p in law.items():
        if n == 2: seps.append(math.dist(p[0], p[1]))
    print(rid, " ".join(out), f"| max single-sample dev {maxdev:.3f}",
          f"| law sep min {min(seps):.3f} max {max(seps):.3f}" if seps else "")

for rid in ["2026-12-14/r3/lab-a/001", "2026-12-14/r3/lab-a/002",
            "2026-12-14/r3/lab-a/003", "2026-12-14/r3/lab-a/004"]:
    score(rid)
