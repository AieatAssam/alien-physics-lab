"""Diagnostic (not a claim): which pair type in the charge-mass pair sum is responsible for the crowd miss
on 2026-12-14/r3 010-013. Zeroes one species-pair type at a time and reports t<=1.5 and full RMSE/L.
Usage: python3 diag_crowd_pairs_2026-12-15.py <repo_root>
"""
import importlib.util, json, math, sys, os
root = sys.argv[1]
spec = importlib.util.spec_from_file_location("cm", os.path.join(root, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)
L = 10.0
orig_accel = cm.accel

def make_accel(zero):
    def accel(pos, sp):
        n = len(pos); acc = [[0.0, 0.0] for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                key = "".join(sorted(sp[i] + sp[j]))
                if key in zero:
                    continue
                dx = pos[j][0] - pos[i][0]; dy = pos[j][1] - pos[i][1]
                r = math.hypot(dx, dy); ux, uy = dx / r, dy / r
                h = cm.K(r) / r ** 2.5
                ci = cm.Q[sp[i]] * cm.Q[sp[j]] / cm.M[sp[i]]
                cj = cm.Q[sp[j]] * cm.Q[sp[i]] / cm.M[sp[j]]
                acc[i][0] += ci * h * ux; acc[i][1] += ci * h * uy
                acc[j][0] -= cj * h * ux; acc[j][1] -= cj * h * uy
        return acc
    return accel

def rmse(pred, meas, tmax=None):
    se = n = 0
    for mp, pp in zip(meas, pred):
        if tmax is not None and mp["t"] > tmax + 1e-9: continue
        for a, b in zip(mp["particles"], pp["particles"]):
            for k in range(2):
                se += (a["pos"][k] - b["pos"][k]) ** 2; n += 1
    return math.sqrt(se / n) / L

variants = {"full": set(), "no AB": {"AB"}, "no AA": {"AA"}, "no BB": {"BB"}, "no CC": {"CC"}, "no BC": {"BC"}, "no AC": {"AC"}}
for i in (10, 11, 12, 13):
    rid = f"2026-12-14/r3/lab-vernier/{i:03d}"
    req = json.load(open(os.path.join(root, "requests", rid + ".json")))
    res = json.load(open(os.path.join(root, "results", rid + ".json")))
    sp = "".join(p["species"] for p in req["setup"]["particles"])
    print(rid[-3:], "species", "".join(sorted(set(p["species"] for p in req["setup"]["particles"]))), "n", len(sp))
    for name, zero in variants.items():
        cm.accel = make_accel(zero)
        pred = cm.predict(req["setup"])
        print(f"   {name:6s} t<=1.5={rmse(pred, res['samples'], 1.5):.4f}  full={rmse(pred, res['samples']):.4f}")
cm.accel = orig_accel
