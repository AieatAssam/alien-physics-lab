"""Classify lab-a in-domain runs for P-0052 (A,B,C; n<=4; initial pair seps in [5,9]) as clean (no measured
pair within 2.5 at any sample) or contact, and report P-0052 predict() RMSE/L for each. Reuses the
inventory domain/scoring logic. Run: python3 -I review_P0052_2026-12-21.py"""
import glob, importlib.util, json, math, os, sys
spec = importlib.util.spec_from_file_location("inv", os.path.join(os.path.dirname(os.path.abspath(__file__)), "inventory_review_2026-12-21.py"))
inv = importlib.util.module_from_spec(spec); spec.loader.exec_module(inv)
ROOT = inv.ROOT
pred = inv.load_model("P-0052")
dom = inv.PAPERS["P-0052"]
rows = []
for rp in sorted(glob.glob(os.path.join(ROOT, "requests/*/r*/lab-a/*.json"))):
    rid = "/".join(rp.split("/")[-4:]).replace(".json", "")
    date, rnd, lab, nnn = rid.split("/")
    rs = os.path.join(ROOT, f"results/{date}/{rnd}/{lab}/{nnn}.json")
    if not os.path.exists(rs): continue
    req = json.load(open(rp)); res = json.load(open(rs))
    if not res.get("samples") or not inv.in_domain(req, dom): continue
    meas = {round(s["t"], 9): [p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]}
    n = len(meas[min(meas)])
    minsep = min(math.dist(mm[i], mm[j]) for mm in meas.values() for i in range(n) for j in range(i+1, n)) if n > 1 else float("nan")
    err = inv.rmse_l(pred(req["setup"]), meas)
    rows.append((rid, "".join(p["species"] for p in req["setup"]["particles"]), req["setup"]["duration"], round(minsep, 2), round(err, 4)))
clean = [r for r in rows if not (r[3] < 2.5)]
contact = [r for r in rows if r[3] < 2.5]
for r in rows: print(r)
print("in-domain runs:", len(rows), "clean:", len(clean), "contact:", len(contact))
print("clean max err:", max((r[4] for r in clean), default=None), "| clean runs > 0.12:", sum(r[4] > 0.12 for r in clean))
print("contact runs > 0.4:", sum(r[4] > 0.4 for r in contact), "| contact max:", max((r[4] for r in contact), default=None))
