"""Compare measured C-C separation series across existing lab-c runs (stdlib only).
Usage: python3 -I cc_sep_compare_2027-01-01.py <repo_root>
"""
import json, math, os, sys
root = sys.argv[1]

def load(req_id):
    date, rnd, lab, nnn = req_id.split("/")
    base = os.path.join(root, "requests", date, rnd, lab, nnn + ".json")
    rbase = os.path.join(root, "results", date, rnd, lab, nnn + ".json")
    return json.load(open(base)), json.load(open(rbase))

def cc_series(req_id):
    req, res = load(req_id)
    sp = [p["species"] for p in req["setup"]["particles"]]
    idx = [i for i, s in enumerate(sp) if s == "C"][:2]
    out = []
    for s in res["samples"]:
        ps = {p["id"]: p for p in s["particles"]}
        a, b = ps[idx[0]]["pos"], ps[idx[1]]["pos"]
        out.append((s["t"], math.dist(a, b)))
    return out

runs = ["2026-12-31/r2/lab-c/001", "2026-12-31/r3/lab-c/001", "2026-12-31/r3/lab-c/002",
        "2026-12-31/r3/lab-c/003", "2026-12-31/r3/lab-c/004"]
series = {r: dict(cc_series(r)) for r in runs}
ts = [0.5, 0.9, 1.0, 1.2, 1.4, 1.5, 1.8, 2.0]
print("t      " + "  ".join(r.split("/")[1] + "/" + r.split("/")[3] for r in runs))
for t in ts:
    row = []
    for r in runs:
        d = series[r]
        key = min(d, key=lambda k: abs(k - t)) if d else None
        row.append("%.3f" % d[key] if key is not None and abs(key - t) < 1e-6 and key in d else "  -   ")
    print("%-6.2f " % t + "  ".join(row))
for r in runs:
    d = series[r]
    tmin = min(d, key=d.get)
    print(r, "min sep %.3f at t %.2f" % (d[tmin], tmin))
