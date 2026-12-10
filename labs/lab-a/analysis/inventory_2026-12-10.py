"""Inventory all lab-a results with N<=2: law vs null RMSE/L, measured min sep, species, r0, T.
Run: python3 -I out/labs/lab-a/analysis/inventory_2026-12-10.py > out/labs/lab-a/analysis/inventory_2026-12-10.txt
"""
import glob, json, math, os, sys, importlib.util
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
sys.argv = sys.argv[:1]
spec = importlib.util.spec_from_file_location("s", os.path.join(ROOT, "out/labs/lab-a/analysis/score_generic_2026-12-10.py"))
s = importlib.util.module_from_spec(spec); spec.loader.exec_module(s)
rows = []
for rp in sorted(glob.glob(os.path.join(ROOT, "results/*/*/lab-a/*.json"))):
    parts = rp.split("/")
    d, r, n = parts[-4], parts[-3], os.path.basename(rp)[:3]
    rid = f"{d}/{r}/lab-a/{n}"
    try:
        req = json.load(open(os.path.join(ROOT, f"requests/{d}/{r}/lab-a/{n}.json")))
    except Exception:
        continue
    P = req["setup"]["particles"]
    if len(P) != 2 or req.get("account") == "review":
        continue
    sps = "".join(sorted(p["species"] for p in P))
    if any(c not in "ABC" for c in sps):
        continue
    try:
        res = json.load(open(rp))
    except Exception:
        continue
    if not res.get("samples"):
        continue
    meas = {round(x["t"], 9): [q["pos"] for q in sorted(x["particles"], key=lambda z: z["id"])] for x in res["samples"]}
    def rmse(pred):
        a = c = 0.0
        for t, mm in meas.items():
            if t not in pred: continue
            for u, v in zip(pred[t], mm):
                a += (u[0]-v[0])**2 + (u[1]-v[1])**2; c += 2
        return math.sqrt(a/c)/10 if c else float("nan")
    try:
        law = s.simulate(req, False); nul = s.simulate(req, True)
    except Exception as e:
        rows.append((rid, sps, "ERR", str(e)[:60])); continue
    r0 = math.dist(P[0]["pos"], P[1]["pos"])
    ecc = math.hypot(*P[0]["vel"]) + math.hypot(*P[1]["vel"]) > 0
    minsep = min(math.dist(a, b) for mm in meas.values() for a, b in [(mm[0], mm[1])])
    rows.append((rid, sps, round(r0, 2), req["setup"]["duration"], "moving" if ecc else "rest",
                 round(rmse(law), 4), round(rmse(nul), 4), round(minsep, 2)))
for row in rows:
    print(*row)
