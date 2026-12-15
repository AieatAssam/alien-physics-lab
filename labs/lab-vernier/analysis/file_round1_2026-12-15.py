"""Files 2026-12-15/r1 research requests 001-004 and writes prereg_round1_2026-12-15.json
(frozen charge-mass model predictions, sparse times) BEFORE any result exists.
Question: is the crowd miss (2026-12-14/r3 010-013) present at rest (static many-body) or only when moving?
Usage: python3 file_round1_2026-12-15.py <out_root> <repo_root>
"""
import importlib.util, json, os, sys
out_root, repo = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("cm", os.path.join(repo, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)

def P(sp, x, y, vx=0.0, vy=0.0):
    return {"species": sp, "pos": [x, y], "vel": [vx, vy]}

def sdt(T):
    return round(T / 2000, 9)

REQS = [
    ("001", "Round 1 pre-registered: A,C,B triangle side 2.5 AT REST, T 3. Static three-body; same geometry as r3/010 with zero velocity. Bar RMSE/L 0.02.",
     [P("A", 3.0, 5.0), P("C", 4.5, 5.0), P("B", 3.75, 5.0 + 2.5 * 0.8660254)], 3.0),
    ("002", "Round 1 pre-registered: A-B pair at rest, sep 2.5 horizontal, T 3. Short-range A-B, unvalidated below sep 5.",
     [P("A", 3.0, 5.0), P("B", 5.5, 5.0)], 3.0),
    ("003", "Round 1 pre-registered: A,C,B,A square side 2.5 AT REST, T 3. Static four-body with mixed species. Bar RMSE/L 0.02.",
     [P("A", 3.0, 3.0), P("C", 5.5, 3.0), P("B", 5.5, 5.5), P("A", 3.0, 5.5)], 3.0),
    ("004", "Round 1 pre-registered: r3/010 geometry AT REST (A,C,B triangle side 2.5), T 10. Matches 010 except zero velocity.",
     [P("A", 3.0, 5.0), P("C", 4.5, 5.0), P("B", 3.75, 5.0 + 2.5 * 0.8660254)], 10.0),
]

prereg = {}
for num, purpose, parts, T in REQS:
    rid = f"2026-12-15/r1/lab-vernier/{num}"
    req = {"request_id": rid, "lab": "lab-vernier", "account": "research", "purpose": purpose,
           "setup": {"particles": parts, "duration": T, "sample_dt": sdt(T)}, "instruments": ["tracker"]}
    d = os.path.join(out_root, "requests", "2026-12-15", "r1", "lab-vernier")
    os.makedirs(d, exist_ok=True)
    json.dump(req, open(os.path.join(d, num + ".json"), "w"), indent=2)
    pred = cm.predict(req["setup"])
    keep = [s for s in pred if abs(s["t"] * 2 - round(s["t"] * 2)) < 1e-9]
    prereg[rid] = {"note": purpose, "falsifier_rmse_over_L": 0.02,
                   "predicted_positions_every_0.5": [[s["t"], *[p["pos"] for p in s["particles"]]] for s in keep]}

os.makedirs(os.path.join(out_root, "labs/lab-vernier/analysis"), exist_ok=True)
json.dump(prereg, open(os.path.join(out_root, "labs/lab-vernier/analysis/prereg_round1_2026-12-15.json"), "w"), indent=1)
print("filed", len(REQS), "requests")
