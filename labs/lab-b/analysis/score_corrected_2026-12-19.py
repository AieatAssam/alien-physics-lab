# Corrected per-coordinate scorer for lab-b (2026-12-19).
# RMSE/L = sqrt(sum of squared x and y errors / (2 * number of samples-particles)) / L.
# Replaces the convention in score_translate_2026-12-18.py, which divided by the particle
# count instead of 2x the particle count and so overstated RMSE/L by sqrt(2).
# Usage: python3 -I score_corrected_2026-12-19.py <repo_root> <request_id> [<request_id> ...]
import sys, math
sys.path.insert(0, sys.argv[1] + "/labs/lab-b/analysis")
import lawlib as lw

root = sys.argv[1]
for rid in sys.argv[2:]:
    s = lw.score(root + "/requests/" + rid + ".json", root + "/results/" + rid + ".json", "flat")
    marks = [0.5, 3, 6, 12, 18, 24, 30]
    row = []
    for m in marks:
        best = min(s["per_t"], key=lambda x: abs(x[0] - m))
        row.append("t=%g:%.4f" % (m, best[1]))
    print(rid, "RMSE/L %.4f" % s["rmse_over_L"], "min_sep %.2f" % s["min_sep_meas"],
          "final %.4f" % s["per_t"][-1][1])
    print("   ", " ".join(row))
