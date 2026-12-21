# lab-b: per-run table for reviewing P-0051 and P-0052. Flags: moving (any |v|>0 at t0), clean (no measured pair within 2.5),
# and whether the id is already in the paper's own evidence list (excluded from review evidence).
# Usage: python3 -I review_table_2026-12-21.py <repo_root> <paper_id> <species_csv> <r_lo> <r_hi> <max_n>
import sys, os, json, math, glob, importlib.util
root, pid, sp_csv, rlo, rhi, nmax = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6])
pdir = os.path.join(root, "papers", pid)
allowed = set(sp_csv.split(","))
spec = importlib.util.spec_from_file_location("m", os.path.join(pdir, "model.py")); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
claim = json.load(open(os.path.join(pdir, "claim.json")))
own = set(e for c in claim["claims"] for e in c["evidence"])
L = 10.0
for req in sorted(glob.glob(os.path.join(root, "requests", "*", "*", "lab-b", "*.json"))):
    d = json.load(open(req)); parts = d["setup"]["particles"]
    sp = [p["species"] for p in parts]; pos = [p["pos"] for p in parts]; vel = [p["vel"] for p in parts]
    if not set(sp) <= allowed or len(parts) > nmax: continue
    ds = [math.dist(pos[i], pos[j]) for i in range(len(pos)) for j in range(i+1, len(pos))]
    if ds and not (rlo - 1e-3 <= min(ds) and max(ds) <= rhi + 1e-3): continue
    rid = d["request_id"]; resf = os.path.join(root, "results", *rid.split("/")[0:4]) + ".json"
    if not os.path.exists(resf): continue
    res = json.load(open(resf))
    if res.get("status") != "ok": continue
    pred = mod.predict(d["setup"]); pmap = {round(s["t"], 6): s for s in pred}
    se = 0.0; n = 0; mins = 99.0
    for s in res["samples"]:
        ps = s["particles"]
        for i in range(len(ps)):
            for j in range(i+1, len(ps)):
                mins = min(mins, math.dist(ps[i]["pos"], ps[j]["pos"]))
        key = round(s["t"], 6)
        if key not in pmap: continue
        for a, b in zip(pmap[key]["particles"], ps):
            se += (a["pos"][0]-b["pos"][0])**2 + (a["pos"][1]-b["pos"][1])**2; n += 1
    rmse = math.sqrt(se / (2*n)) / L if n else float("nan")
    moving = any(abs(v[0]) + abs(v[1]) > 1e-9 for v in vel)
    print("%s N=%d T=%g %s %s minsep=%.2f err=%.4f %s" % (rid, len(parts), d["setup"]["duration"], "".join(sp),
          "moving" if moving else "rest", mins, rmse, "OWN-EVIDENCE" if rid in own else "eligible"))
