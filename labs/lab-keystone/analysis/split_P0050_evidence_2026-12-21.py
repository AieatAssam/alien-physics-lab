"""Split P-0050's cited evidence into clean (no measured pair closer than 2.5) and contact runs,
and score P-0050 predict() on each. Usage: python3 -I split_P0050_evidence_2026-12-21.py <repo_root> <out_json>
"""
import importlib.util, json, math, os, sys

root, out_path = sys.argv[1], sys.argv[2]
mpath = os.path.join(root, "papers", "P-0050", "model.py")
spec = importlib.util.spec_from_file_location("p0050", mpath)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
ids = json.load(open(os.path.join(root, "papers", "P-0050", "claim.json")))["claims"][0]["evidence"]
rows = []
for rid in ids:
    date, rnd, lab, nnn = rid.split("/")
    base = os.path.join(root)
    req_p = os.path.join(base, "requests", date, rnd, lab, nnn + ".json")
    res_p = os.path.join(base, "results", date, rnd, lab, nnn + ".json")
    if not (os.path.exists(req_p) and os.path.exists(res_p)):
        rows.append({"id": rid, "missing": True}); continue
    req = json.load(open(req_p)); res = json.load(open(res_p))
    if "samples" not in res:
        rows.append({"id": rid, "missing": True}); continue
    setup = req["setup"]
    pred = mod.predict(setup)
    se = n = 0; min_sep = float("inf")
    for ps, pm in zip(pred, res["samples"]):
        P, M = ps["particles"], pm["particles"]
        for a, b in zip(P, M):
            for k in range(2):
                se += (a["pos"][k] - b["pos"][k]) ** 2; n += 1
        for a in range(len(M)):
            for b in range(a + 1, len(M)):
                min_sep = min(min_sep, math.dist(M[a]["pos"], M[b]["pos"]))
    rmse = math.sqrt(se / n) / 10.0 if n else float("nan")
    rows.append({"id": rid, "N": len(setup["particles"]), "T": setup["duration"],
                 "species": "".join(p["species"] for p in setup["particles"]),
                 "rmse_over_L": rmse, "min_measured_sep": (None if min_sep == float("inf") else min_sep)})
    print(rid, rows[-1]["N"], round(rmse, 4), rows[-1]["min_measured_sep"], flush=True)
json.dump(rows, open(out_path, "w"), indent=1)
ok = [r for r in rows if "rmse_over_L" in r]
clean = [r for r in ok if r["min_measured_sep"] is None or r["min_measured_sep"] >= 2.5]
contact = [r for r in ok if r not in clean]
print("scored", len(ok), "missing", len(rows) - len(ok))
print("clean", len(clean), "max rmse", max(r["rmse_over_L"] for r in clean) if clean else None,
      "above 0.1", sum(r["rmse_over_L"] > 0.1 for r in clean))
print("contact", len(contact), "max rmse", max(r["rmse_over_L"] for r in contact) if contact else None,
      "above 0.1", sum(r["rmse_over_L"] > 0.1 for r in contact))
