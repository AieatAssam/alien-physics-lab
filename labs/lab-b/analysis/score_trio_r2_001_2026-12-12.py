import sys, json, math
sys.path.insert(0, sys.argv[1])
import lawlib
req = sys.argv[2]; res = sys.argv[3]
for mode in ["flat", "sqrt"]:
    r = lawlib.score(req, res, mode=mode)
    print(mode, "rmse/L=%.4f" % r["rmse_over_L"], "min_sep_meas=%.3f at t=%s" % (r["min_sep_meas"], r["t_min"]), "n=%d" % r["n_samp"])
    for t, e in r["per_t"][::20]:
        print("  t=%.2f err/L=%.4f" % (t, e))
