"""Score 2026-12-15/r3/lab-b/001..003 with the flat law (no core). Usage: python3 -I score_r3_2026-12-15.py <repo_root> <lawlib_dir>"""
import sys, math
root, ldir = sys.argv[1], sys.argv[2]
sys.path.insert(0, ldir)
import lawlib as lw
for nnn in ["001", "002", "003"]:
    rq = f"{root}/requests/2026-12-15/r3/lab-b/{nnn}.json"
    rs = f"{root}/results/2026-12-15/r3/lab-b/{nnn}.json"
    r = lw.score(rq, rs, "flat")
    print(nnn, "RMSE/L=%.4f" % r["rmse_over_L"], "min_meas_sep=%.3f at t=%s" % (r["min_sep_meas"], r["t_min"]), "n_samp=", r["n_samp"])
    for t, e in r["per_t"][::max(1, len(r["per_t"]) // 8)]:
        print("   t=%.2f e=%.4f" % (t, e))
