"""Score 2026-12-14/r3/lab-vernier/001-013 against the frozen charge-mass model (pre-registered bars).
Pooled RMSE over (sample, particle, coord) divided by L=10, full run and early window t<=1.5 and t<=3.
Usage: python3 score_round3_2026-12-15.py <repo_root>
"""
import importlib.util, json, math, sys, os

root = sys.argv[1]
spec = importlib.util.spec_from_file_location(
    "cm", os.path.join(root, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cm)
L = 10.0
prereg = json.load(open(os.path.join(root, "labs/lab-vernier/analysis/prereg_round3_2026-12-14.json")))

def rmse(pred, meas, tmax=None):
    se, n = 0.0, 0
    for mp, pp in zip(meas, pred):
        if tmax is not None and mp["t"] > tmax + 1e-9:
            continue
        for a, b in zip(mp["particles"], pp["particles"]):
            for k in range(2):
                se += (a["pos"][k] - b["pos"][k]) ** 2
                n += 1
    return math.sqrt(se / n) / L if n else float("nan")

rows = []
for i in range(1, 14):
    rid = f"2026-12-14/r3/lab-vernier/{i:03d}"
    req = json.load(open(os.path.join(root, f"requests/{rid}.json".replace("2026-12-14/r3/lab-vernier/", "2026-12-14/r3/lab-vernier/"))))
    res = json.load(open(os.path.join(root, "results", rid + ".json")))
    if res.get("status") != "ok":
        rows.append((rid, "NOT_OK", None)); continue
    pred = cm.predict(req["setup"])
    # results carry species implicitly; the model uses the request's species order
    full = rmse(pred, res["samples"])
    e15 = rmse(pred, res["samples"], 1.5)
    e3 = rmse(pred, res["samples"], 3.0)
    bar = prereg[rid]["falsifier_rmse_over_L"]
    rows.append((rid, prereg[rid]["note"], dict(full=full, t1_5=e15, t3=e3, bar=bar,
                                              verdict="pass" if full <= bar else "FAIL",
                                              n_particles=len(req["setup"]["particles"]),
                                              duration=req["setup"]["duration"])))
for rid, note, d in rows:
    if d is None:
        print(rid, note); continue
    print(f"{rid[-3:]} n={d['n_particles']} T={d['duration']:<4} full={d['full']:.4f} t<=1.5={d['t1_5']:.4f} "
          f"t<=3={d['t3']:.4f} bar={d['bar']} {d['verdict']:5s} | {note[:70]}")
