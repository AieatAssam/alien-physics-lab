"""K-scale scan for same-species runs (round-1 2026-12-11 and r3 2026-12-10). Usage: python3 -I <this> <repo_root>"""
import sys, os
root = sys.argv[1]
sys.path.insert(0, os.path.join(root, "labs/lab-b/analysis"))
import lawlib
base = list(lawlib.K_NODES)
cases = [("r1/001 A-A r0=5 T30", "2026-12-11/r1/lab-b/001"), ("r1/002 A-A r0=8.5 T30", "2026-12-11/r1/lab-b/002"),
         ("r1/007 A-A ff T4", "2026-12-11/r1/lab-b/007"), ("r3/001 A-A r0=7 T30", "2026-12-10/r3/lab-b/001"),
         ("r1/003 C-C r0=5 T30", "2026-12-11/r1/lab-b/003"), ("r1/004 C-C r0=8.5 T30", "2026-12-11/r1/lab-b/004"),
         ("r1/008 C-C ff T5", "2026-12-11/r1/lab-b/008"), ("r3/002 C-C r0=7 T30", "2026-12-10/r3/lab-b/002")]
scales = [0.90, 0.95, 0.98, 1.00, 1.02, 1.05, 1.10]
print("case".ljust(24), " ".join("s=%.2f" % s for s in scales))
for name, rid in cases:
    d, n = rid.rsplit("/", 1)
    rq = os.path.join(root, "requests", d, n + ".json")
    rs = os.path.join(root, "results", d, n + ".json")
    vals = []
    for s in scales:
        lawlib.K_NODES[:] = [k * s for k in base]
        vals.append(lawlib.score(rq, rs)["rmse_over_L"])
    lawlib.K_NODES[:] = base
    print(name.ljust(24), " ".join("%.4f" % v for v in vals))
