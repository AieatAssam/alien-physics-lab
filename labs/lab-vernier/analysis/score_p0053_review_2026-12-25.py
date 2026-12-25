"""Score lab-vernier runs against P-0053's own predict() (read-only review scorer).
Run: python3 -I score_p0053_review_2026-12-25.py <repo_root> <rid> [...]
Reports: in-domain check against P-0053 claim (species, n <= max_particles, initial sep in r_range),
RMSE/L over the whole run, over the claim window t <= 2, measured min separation, and the paper's
predicted min separation (to see whether the run is contact-dominated).
Error = RMSE between predicted and measured positions / L (L = 10), pooled over samples, particles, coords.
"""
import importlib.util, json, math, os, sys

REPO = sys.argv[1]
L = 10.0
spec = importlib.util.spec_from_file_location("p0053", os.path.join(REPO, "papers/P-0053/model.py"))
pm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pm)
CLAIM = json.load(open(os.path.join(REPO, "papers/P-0053/claim.json")))["claims"][0]
DOM = CLAIM["domain"]
PRED_ERR = CLAIM["predicted_error"]


def msep(ps):
    return min(math.dist(ps[i], ps[j]) for i in range(len(ps)) for j in range(i + 1, len(ps)))


for rid in sys.argv[2:]:
    req = json.load(open(os.path.join(REPO, "requests", rid + ".json")))
    res = json.load(open(os.path.join(REPO, "results", rid + ".json")))
    setup = req["setup"]
    parts = setup["particles"]
    init_sep = msep([p["pos"] for p in parts])
    in_dom = (all(p["species"] in DOM["species"] for p in parts)
              and len(parts) <= DOM["max_particles"]
              and DOM["r_range"][0] <= init_sep <= DOM["r_range"][1])
    try:
        pred = pm.predict(setup)
    except Exception as e:  # a refusal in domain is a failed replication
        print(f"{rid}: predict() raised {e!r}")
        continue
    samp = res["samples"]

    def pooled(tmax):
        se = cnt = 0
        for k, s in enumerate(samp):
            if tmax is not None and s["t"] > tmax + 1e-9:
                break
            for a, b in zip(s["particles"], pred[k]["particles"]):
                for c in range(2):
                    se += (a["pos"][c] - b["pos"][c]) ** 2
                    cnt += 1
        return math.sqrt(se / cnt) / L if cnt else float("nan")

    meas_min = min(msep([p["pos"] for p in s["particles"]]) for s in samp)
    pred_min = min(msep([p["pos"] for p in s["particles"]]) for s in pred)
    t_pred_sub1 = next((s["t"] for s in pred if msep([p["pos"] for p in s["particles"]]) < 1.0), None)
    t_meas_sub1 = next((s["t"] for s in samp if msep([p["pos"] for p in s["particles"]]) < 1.0), None)
    print(f"{rid} {''.join(p['species'] for p in parts)} n={len(parts)} T={setup['duration']} "
          f"init_sep={init_sep:.3f} in_domain={in_dom} cost={res.get('cost')}")
    print(f"  RMSE/L t<=2: {pooled(2.0):.4f}   whole run: {pooled(None):.4f}   (predicted_error {PRED_ERR}, bar 3x = {3*PRED_ERR:.3f})")
    print(f"  min sep measured {meas_min:.3f} (first <1 at t={t_meas_sub1}); paper min sep {pred_min:.3f} (first <1 at t={t_pred_sub1})")
    for tp in (0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0):
        row = [k for k, s in enumerate(samp) if abs(s["t"] - tp) < 1e-6]
        if row:
            k = row[0]
            se = sum((a["pos"][c] - b["pos"][c]) ** 2 for a, b in zip(samp[k]["particles"], pred[k]["particles"]) for c in range(2))
            print(f"    t={tp:4.1f} inst RMSE/L={math.sqrt(se/(2*len(parts)))/L:.4f} meas_sep={msep([p['pos'] for p in samp[k]['particles']]):.3f} pred_sep={msep([p['pos'] for p in pred[k]['particles']]):.3f}")
