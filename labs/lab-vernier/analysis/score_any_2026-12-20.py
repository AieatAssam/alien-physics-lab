"""Score any lab-vernier request/result pair against the frozen charge-mass model (read-only).
Run: python3 -I score_any_2026-12-20.py <repo_root> <date/rN/lab-vernier/NNN> [...]
Prints the RMSE/L over the whole run, and over the window up to the first model pair separation below 2.0.
"""
import importlib.util, json, math, os, sys
REPO = sys.argv[1]
spec = importlib.util.spec_from_file_location("cm", os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)
L = 10.0
for rid in sys.argv[2:]:
    req = json.load(open(os.path.join(REPO, "requests", rid + ".json")))
    res = json.load(open(os.path.join(REPO, "results", rid + ".json")))
    setup = req["setup"]; pred = cm.predict(setup); samp = res["samples"]
    def msep(ps):
        return min(math.dist(ps[i], ps[j]) for i in range(len(ps)) for j in range(i + 1, len(ps))) if len(ps) > 1 else 9e9
    cut = None
    for s in pred:
        if msep([p["pos"] for p in s["particles"]]) < 2.0:
            cut = s["t"]; break
    def pooled(tmax):
        se = cnt = 0
        for k, s in enumerate(samp):
            if tmax is not None and s["t"] > tmax + 1e-9: break
            for a, b in zip(s["particles"], pred[k]["particles"]):
                for c in range(2):
                    se += (a["pos"][c] - b["pos"][c]) ** 2; cnt += 1
        return math.sqrt(se / cnt) / L if cnt else float("nan")
    print(f"{rid} n={len(setup['particles'])} {''.join(p['species'] for p in setup['particles'])} "
          f"T={setup['duration']} cost={res.get('cost')} whole={pooled(None):.4f} "
          f"win(<=sub2 {cut})={pooled(cut):.4f}")
