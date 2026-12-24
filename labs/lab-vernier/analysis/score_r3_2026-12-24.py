"""Score a lab-vernier run against the frozen charge-mass model at pre-registered windows (read-only).
Run: python3 -I score_r3_2026-12-24.py <repo_root> <date/rN/lab-vernier/NNN> [...]
Prints pooled RMSE/L for the window t<=1.38 (pre-registered sub-1 onset), t<=1.77, whole run,
the residual at selected times, and the first time the residual exceeds 0.03.
"""
import importlib.util, json, math, os, sys

REPO = sys.argv[1]
spec = importlib.util.spec_from_file_location(
    "cm", os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cm)
L = 10.0


def msep(ps):
    return min(math.dist(ps[i], ps[j]) for i in range(len(ps)) for j in range(i + 1, len(ps)))


for rid in sys.argv[2:]:
    req = json.load(open(os.path.join(REPO, "requests", rid + ".json")))
    res = json.load(open(os.path.join(REPO, "results", rid + ".json")))
    setup = req["setup"]
    pred = cm.predict(setup)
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

    # Instantaneous residual per sample
    inst = []
    for k, s in enumerate(samp):
        se = 0.0
        for a, b in zip(s["particles"], pred[k]["particles"]):
            se += (a["pos"][0] - b["pos"][0]) ** 2 + (a["pos"][1] - b["pos"][1]) ** 2
        inst.append((s["t"], math.sqrt(se / (2 * len(s["particles"]))) / L,
                     msep([p["pos"] for p in s["particles"]])))

    first_030 = next((t for t, r, _ in inst if r > 0.03), None)
    first_sub1 = next((t for t, _, d in inst if False), None)
    pred_sub1 = next((s["t"] for s in pred if msep([p["pos"] for p in s["particles"]]) < 1.0), None)
    pred_wall = next((s["t"] for s in pred
                      if any(min(p["pos"]) < 1.0 or max(p["pos"]) > L - 1.0 for p in s["particles"])), None)
    print(f"{rid} n={len(setup['particles'])} {''.join(p['species'] for p in setup['particles'])} "
          f"T={setup['duration']} cost={res.get('cost')}")
    print(f"  window t<=1.38 RMSE/L={pooled(1.38):.4f}  t<=1.77 RMSE/L={pooled(1.77):.4f}  whole={pooled(None):.4f}")
    print(f"  frozen-model first sub-1 t={pred_sub1}  first wall<1.0 t={pred_wall}")
    print(f"  first sample with residual>0.03: t={first_030}")
    for t_probe in (0.0, 0.75, 1.38, 1.77, 2.5, 3.0, 4.0, 6.0, 10.0, 15.0, 20.0, 25.0, 30.0):
        row = min(inst, key=lambda x: abs(x[0] - t_probe))
        print(f"    t={row[0]:6.3f} inst_res={row[1]:.4f} min_sep_meas={row[2]:.3f}")
