"""Offline re-score of ALL lab-a runs (own request ids only) under three tail laws:
flat (K(r>9)=11.624), s0.7 (x0.7 flat), p1.5 ((9/r)^1.5 tail). Integrator: triple_additivity_2026-12-13.py
(read-only). Reports per run: species, N, initial min/max pair sep, max initial speed, duration,
RMSE/L over all particles up to t<=min(T,30). Writes a CSV to out/labs/lab-a/analysis/archive_tail_2026-12-19.csv.
Run: python3 -I score_archive_tail_2026-12-19.py [filter-substring]"""
import csv, glob, importlib.util, json, math, os, sys

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
OUT = os.path.join(ROOT, "out/labs/lab-a/analysis/archive_tail_2026-12-19.csv")
spec = importlib.util.spec_from_file_location("ta", f"{ROOT}/labs/lab-a/analysis/triple_additivity_2026-12-13.py")
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
K_BASE = ta.K

def make_K(mult=1.0, p=0.0):
    def K(r):
        if r <= 9.0:
            return K_BASE(r)
        return 11.624 * mult * (9.0 / r) ** p
    return K

LAWS = {"flat": make_K(), "s07": make_K(mult=0.7), "p15": make_K(p=1.5)}
filt = sys.argv[1] if len(sys.argv) > 1 else ""

rows = []
for f in sorted(glob.glob(f"{ROOT}/requests/*/*/lab-a/*.json")):
    rid = "/".join(f.split("/")[-4:]).replace(".json", "")
    if filt not in rid:
        continue
    rfile = f
    resfile = f.replace("/requests/", "/results/")
    if not os.path.exists(resfile):
        continue
    res = json.load(open(resfile))
    if res.get("status", "ok") != "ok" and "samples" not in res:
        continue
    req = json.load(open(rfile))
    parts = req["setup"]["particles"]
    n = len(parts)
    sp = "".join(sorted(p["species"] for p in parts))
    d = [math.dist(parts[i]["pos"], parts[j]["pos"]) for i in range(n) for j in range(i + 1, n)]
    vmax = max(math.hypot(*p["vel"]) for p in parts)
    T = req["setup"]["duration"]
    _, meas = ta.load(rid)
    if not meas:
        continue
    row = {"rid": rid, "N": n, "species": sp, "rmin": round(min(d), 2) if d else 0.0,
           "rmax": round(max(d), 2) if d else 0.0, "vmax": round(vmax, 2), "T": T}
    for lname, K in LAWS.items():
        ta.K = K
        law = ta.run(req)
        row[lname] = round(ta.rmse_upto(law, meas, range(n), min(T, 30)), 4)
    ta.K = K_BASE
    rows.append(row)

with open(OUT, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()) if rows else ["rid"])
    w.writeheader(); w.writerows(rows)
print(f"wrote {len(rows)} rows to {OUT}")
