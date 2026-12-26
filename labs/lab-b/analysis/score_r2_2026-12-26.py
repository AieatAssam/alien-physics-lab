# Scores 2026-12-26 r2 lab-b runs 001-020 against the P-0053 pair law (pre-registered design, NOTEBOOK round 2).
import sys
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-b/analysis")
import score_lib as sl
M = "/home/runner/work/alien-physics-lab/alien-physics-lab/papers/P-0053/model.py"
for k in range(1, 21):
    rid = "2026-12-26/r2/lab-b/%03d" % k
    sp, rs, vmax, dur = sl.species_and_r(rid)
    full = sl.score(M, rid)
    t2 = sl.score(M, rid, t_max=2.0)
    cost = sl.load_result(rid).get("cost")
    f = ("%.4f" % full["rmse_over_L"]) if full["status"] == "ok" else full["reason"][:30]
    g = ("%.4f" % t2["rmse_over_L"]) if t2["status"] == "ok" else t2["reason"][:30]
    print("%03d %-4s r=%-18s vmax=%.2f T=%-4s cost=%s  full=%s  t<=2=%s" % (
        k, sp, ",".join("%.2f" % x for x in rs), vmax, dur, cost, f, g))
