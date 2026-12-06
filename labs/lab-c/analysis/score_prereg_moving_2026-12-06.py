"""Score the pre-registered moving-particle test (2026-12-05 r3, lab-c) with the fixed rule.

Predictions come from the pre-registration module (unchanged P-0036 law + free flight), re-run here
in memory. Measured data: results/2026-12-05/r3/lab-c/00N.json (tracker positions, t > 0).
Usage: python3 -I score_prereg_moving_2026-12-06.py <repo_root> <prereg_module_path>
"""
import importlib.util, json, math, os, sys

repo, prereg_path = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("prereg", prereg_path)
pr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pr)

L = pr.L
BAR = 0.021
FF_MIN = 0.012


def measured(path):
    with open(path) as fh:
        res = json.load(fh)
    out = []
    for s in res["samples"]:
        if s["t"] <= 0:
            continue
        out.append((s["t"], [p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])]))
    return out, res


def compare(pred_samples, meas):
    """pred_samples: list of {'t','pos'}; meas: list of (t, positions). Match by t."""
    pmap = {round(s["t"], 6): s["pos"] for s in pred_samples}
    pairs_p, pairs_m = [], []
    for t, pos in meas:
        key = round(t, 6)
        if key in pmap:
            pairs_p.append(pmap[key]); pairs_m.append(pos)
    return pr.rmse_over_L(pairs_p, pairs_m), len(pairs_p)


rows = []
for d in pr.DESIGNS:
    path = os.path.join(repo, "results", "2026-12-05", "r3", "lab-c", d["id"] + ".json")
    meas, raw = measured(path)
    law, msep = pr.rk4_run(d["pos"], d["vel"], d["sp"], True)
    free, _ = pr.rk4_run(d["pos"], d["vel"], d["sp"], False)
    e_law, n = compare(law, meas)
    e_free, _ = compare(free, meas)
    law_vs_free, _ = compare(free, [(s["t"], s["pos"]) for s in law if s["t"] > 0])
    rows.append((d["id"], d["name"], raw["cost"], n, e_law, e_free, law_vs_free, msep))

print(f"{'id':4} {'design':36} {'n':>4} {'RMSE/L law':>11} {'RMSE/L free':>12} {'law-vs-free':>12} {'pred minsep':>11}")
for r in rows:
    print(f"{r[0]:4} {r[1]:36} {r[3]:4d} {r[4]:11.4f} {r[5]:12.4f} {r[6]:12.4f} {r[7]:11.3f}")

within = sum(1 for r in rows if r[4] <= BAR)
above = sum(1 for r in rows if r[4] > BAR)
ff_ok = sum(1 for r in rows if r[6] >= FF_MIN)
print()
print(f"within bar {BAR}: {within}/6   above bar: {above}/6   force-matters (law vs free >= {FF_MIN}): {ff_ok}/6")
if within >= 5 and ff_ok >= 4:
    verdict = "SUPPORTED"
elif above >= 3:
    verdict = "REFUTED"
else:
    verdict = "INCONCLUSIVE"
print("VERDICT (fixed rule):", verdict)
