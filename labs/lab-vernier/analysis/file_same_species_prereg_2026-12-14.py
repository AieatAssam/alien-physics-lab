"""File round-2 research requests 001-008 (2026-12-14, r2, lab-vernier): same-species and A-B characterisation at rest,
T 2.5, plus the pre-registered predictions of charge_mass_model_2026-12-14.py (frozen before results).
Pre-registered falsifier: full-run RMSE/L > 0.012 (2.4 x the 0.005 noise floor) means the charge-mass coefficient
Q_i Q_j / M_i with the A-C K(r) shape does not describe that pair. Usage: python3 -I <this> <repo root> <out root>
"""
import importlib.util, json, math, os, sys
ROOT, OUT = sys.argv[1], sys.argv[2]
DATE, RND, LAB = "2026-12-14", "r2", "lab-vernier"
d = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("cm", os.path.join(d, "charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)
T = 2.5
DT = round(T / 2000, 9)
RUNS = [
    ("A-A horizontal sep 5.0 at rest", [("A", 2.5, 5.0), ("A", 7.5, 5.0)]),
    ("A-A vertical sep 5.0 at rest", [("A", 5.0, 2.5), ("A", 5.0, 7.5)]),
    ("A-A horizontal sep 6.5 at rest", [("A", 1.75, 5.0), ("A", 8.25, 5.0)]),
    ("C-C horizontal sep 5.0 at rest", [("C", 2.5, 5.0), ("C", 7.5, 5.0)]),
    ("C-C vertical sep 5.0 at rest", [("C", 5.0, 2.5), ("C", 5.0, 7.5)]),
    ("C-C horizontal sep 6.5 at rest", [("C", 1.75, 5.0), ("C", 8.25, 5.0)]),
    ("B-B horizontal sep 5.0 at rest", [("B", 2.5, 5.0), ("B", 7.5, 5.0)]),
    ("A-B horizontal sep 5.0 at rest", [("A", 2.5, 5.0), ("B", 7.5, 5.0)]),
]
pred = {}
for k, (note, parts) in enumerate(RUNS, start=1):
    rid = f"{DATE}/{RND}/{LAB}/{k:03d}"
    setup = {"particles": [{"species": s, "pos": [x, y], "vel": [0.0, 0.0]} for s, x, y in parts],
             "duration": T, "sample_dt": DT}
    req = {"request_id": rid, "lab": LAB, "account": "research",
           "purpose": ("Same-species and A-B characterisation at rest, T 2.5: " + note +
                       ". Pre-registered: charge-mass coefficient QiQj/Mi with the A-C K(r); full RMSE/L > 0.012 falsifies."),
           "setup": setup, "instruments": ["tracker"]}
    dd = os.path.join(OUT, "requests", DATE, RND, LAB)
    os.makedirs(dd, exist_ok=True)
    assert not os.path.exists(os.path.join(dd, f"{k:03d}.json")), "id already used"
    with open(os.path.join(dd, f"{k:03d}.json"), "w") as f:
        json.dump(req, f, indent=2); f.write("\n")
    traj = cm.predict(setup)
    pred[rid] = {"note": note, "cost": round(1 + 0.02 * 2 * T, 2),
                 "predicted_positions_every_0.5": [[s["t"]] + [p["pos"] for p in s["particles"]]
                                                  for s in traj if round(s["t"] * 2, 9) == round(s["t"] * 2)]}
    print(rid, note, "cost", pred[rid]["cost"])
with open(os.path.join(OUT, "labs", LAB, "analysis", "prereg_same_species_2026-12-14.json"), "w") as f:
    json.dump({"model": "charge_mass_model_2026-12-14.py", "falsifier_full_RMSE_L": 0.012, "runs": pred}, f)
print("filed", len(RUNS), "research requests; total cost", round(len(RUNS) * (1 + 0.02 * 2 * T), 2))
