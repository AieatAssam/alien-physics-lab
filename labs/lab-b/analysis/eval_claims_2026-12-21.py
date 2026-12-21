# lab-b: score a paper's own predict() on lab-b's existing in-domain runs.
# Usage: python3 -I eval_claims_2026-12-21.py <repo_root> <paper_dir> <max_species_csv> <r_lo> <r_hi> <max_n> [tmax]
# RMSE/L: sqrt(sum of squared x,y errors / (2 * samples * particles)) / L, L = 10 (per-coordinate pooled).
import sys, os, json, math, glob, importlib.util

root, pdir, sp_csv, rlo, rhi, nmax = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6])
tmax = float(sys.argv[7]) if len(sys.argv) > 7 else None
allowed = set(sp_csv.split(","))
spec = importlib.util.spec_from_file_location("paper_model", os.path.join(pdir, "model.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

L = 10.0
rows = []
for req in sorted(glob.glob(os.path.join(root, "requests", "*", "*", "lab-b", "*.json"))):
    d = json.load(open(req))
    parts = d["setup"]["particles"]
    sp = [p["species"] for p in parts]
    if not set(sp) <= allowed or len(parts) > nmax:
        continue
    pos = [p["pos"] for p in parts]
    dmin = min(math.dist(pos[i], pos[j]) for i in range(len(pos)) for j in range(i + 1, len(pos))) if len(pos) > 1 else None
    if dmin is not None and not (rlo - 1e-3 <= min(math.dist(pos[i], pos[j]) for i in range(len(pos)) for j in range(i+1, len(pos))) and max(math.dist(pos[i], pos[j]) for i in range(len(pos)) for j in range(i+1, len(pos))) <= rhi + 1e-3):
        continue
    rid = d["request_id"]
    resf = os.path.join(root, "results", rid.split("/", 1)[0] + "/" + "/".join(rid.split("/")[1:3]) + "/" + rid.split("/")[3] + ".json")
    resf = os.path.join(root, "results", *rid.split("/")[0:4]) + ".json"
    if not os.path.exists(resf):
        continue
    res = json.load(open(resf))
    if res.get("status") != "ok":
        continue
    try:
        pred = mod.predict(d["setup"])
    except Exception as e:
        rows.append((rid, "REFUSED: %s" % e, None, None, None))
        continue
    pmap = {round(s["t"], 6): s for s in pred}
    se, n = 0.0, 0
    maxerr_t = 0.0
    mins = None
    for s in res["samples"]:
        if tmax is not None and s["t"] > tmax + 1e-9:
            continue
        key = round(s["t"], 6)
        if key not in pmap:
            continue
        for mp, mp_meas in zip(pmap[key]["particles"], s["particles"]):
            dx = mp["pos"][0] - mp_meas["pos"][0]
            dy = mp["pos"][1] - mp_meas["pos"][1]
            se += dx * dx + dy * dy
            n += 1
    for s in res["samples"]:
        ps = s["particles"]
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                r = math.dist(ps[i]["pos"], ps[j]["pos"])
                mins = r if mins is None or r < mins else mins
    rmse = math.sqrt(se / (2 * n)) / L if n else float("nan")
    rows.append((rid, "%.4f" % rmse, "N=%d" % len(parts), "T=%g" % d["setup"]["duration"], "minsep=%.2f" % mins if mins is not None else "minsep=na"))

for r in rows:
    print(" ".join(str(x) for x in r))
print("n_runs", len(rows))
