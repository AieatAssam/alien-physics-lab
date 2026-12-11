import sys, os
root = sys.argv[1]
sys.path.insert(0, os.path.join(root, "out/labs/lab-b/analysis"))
import lawlib
for n in sys.argv[2:]:
    req = os.path.join(root, "requests/2026-12-10/r3/lab-b", n + ".json")
    res = os.path.join(root, "results/2026-12-10/r3/lab-b", n + ".json")
    s = lawlib.score(req, res)
    pts = s["per_t"]
    out = []
    for lo in range(0, 30, 5):
        vals = [e for t, e in pts if lo < t <= lo + 5]
        if vals: out.append("%d-%d:%.4f" % (lo, lo + 5, sum(vals)/len(vals)))
    print(n, " ".join(out))
