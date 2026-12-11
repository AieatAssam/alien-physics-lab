import sys, os
root = sys.argv[1]
sys.path.insert(0, os.path.join(root, "out/labs/lab-b/analysis"))
import lawlib
base = lawlib.K_NODES[:]
runs = [("001", "A-A circ r0 7"), ("003", "A-B circ r0 7"), ("002", "C-C circ r0 7"), ("005", "A-C rest gap3")]
for n, lab in runs:
    req = os.path.join(root, "requests/2026-12-10/r3/lab-b", n + ".json")
    res = os.path.join(root, "results/2026-12-10/r3/lab-b", n + ".json")
    row = []
    for s in [0.97, 0.985, 1.0, 1.015, 1.03]:
        lawlib.K_NODES[:] = [k * s for k in base]
        row.append("s=%.3f:%.4f" % (s, lawlib.score(req, res)["rmse_over_L"]))
    lawlib.K_NODES[:] = base
    print(n, lab, " | ".join(row))
