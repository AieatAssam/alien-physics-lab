"""Scan every lab-a result for runs inside P-0048's stated domain (species all in {A,C}, N <= 2,
initial separation in [4,7]) and score P-0048 predict() against them (full run, t<=15, t>15).
Run: python3 -I scan_P0048_domain_2026-12-11.py"""
import importlib.util, json, math, os, glob
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p0048", os.path.join(ROOT, "papers/P-0048/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
L = 10.0
rows = []
for rp in sorted(glob.glob(os.path.join(ROOT, "requests/*/r*/lab-a/*.json"))):
    rel = os.path.relpath(rp, os.path.join(ROOT, "requests"))
    date_r, _, _ = rel.partition("/lab-a/")
    parts_id = rel.replace(".json", "")
    rid = parts_id  # e.g. 2026-12-11/r1/lab-a/011
    rfile = rp
    resfile = os.path.join(ROOT, "results", rel)
    if not os.path.exists(resfile):
        continue
    req = json.load(open(rfile)); res = json.load(open(resfile))
    parts = req["setup"]["particles"]
    if len(parts) > 2 or not parts:
        continue
    sps = [p["species"] for p in parts]
    if not all(s in ("A", "C") for s in sps):
        continue
    if len(parts) == 2:
        r0 = math.dist(parts[0]["pos"], parts[1]["pos"])
        if not (4.0 <= r0 <= 7.0):
            continue
    else:
        continue
    if res.get("status") != "ok":
        continue
    try:
        pred = {round(s["t"], 9): s["particles"] for s in m.predict(req["setup"])}
    except Exception as e:
        rows.append((rid, "".join(sorted(sps)), r0, req["setup"]["duration"], "REFUSED: %s" % e))
        continue
    acc = {"all": [0.0, 0], "early": [0.0, 0], "late": [0.0, 0]}
    for s in res["samples"]:
        t = round(s["t"], 9)
        if t not in pred:
            continue
        mm = sorted(s["particles"], key=lambda q: q["id"])
        keys = ["all", "early" if t <= 15 else "late"]
        for a, b in zip(pred[t], mm):
            sq = (a["pos"][0] - b["pos"][0]) ** 2 + (a["pos"][1] - b["pos"][1]) ** 2
            for k in keys:
                acc[k][0] += sq; acc[k][1] += 2
    def rm(k):
        s2, c = acc[k]
        return math.sqrt(s2 / c) / L if c else float("nan")
    rows.append((rid, "".join(sorted(sps)), r0, req["setup"]["duration"],
                 "all %.4f | t<=15 %.4f | t>15 %.4f" % (rm("all"), rm("early"), rm("late"))))
for r in rows:
    print(*r, sep="  ")
print("n in domain-candidates:", len(rows))
