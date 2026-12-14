"""File round-3 research requests 001-013 (2026-12-14, r3, lab-vernier) and pre-register predictions.
Predictions come from charge_mass_model_2026-12-14.py (frozen, unchanged this round). Predictions are stored
sparsely (every 0.5 time units) and the falsifier bar for each run is written before results post.
Usage: python3 -I file_round3_2026-12-14.py <out root>
"""
import importlib.util, json, math, os, sys
OUT = sys.argv[1]
DATE, RND, LAB = "2026-12-14", "r3", "lab-vernier"
d = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("cm", os.path.join(d, "charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)
K = 0.02
T3 = 3.0
RUNS = [
    # (note, bar, duration, [(species, x, y, vx, vy)])
    ("A-A at rest, horizontal, sep 6.0 (control for 002/003)", 0.012, T3,
     [("A", 2.0, 5.0, 0, 0), ("A", 8.0, 5.0, 0, 0)]),
    ("A-A head-on approach, speed 0.5 each, sep 6.0 (geometry of r1/003, T 3)", 0.012, T3,
     [("A", 2.0, 5.0, 0.5, 0), ("A", 8.0, 5.0, -0.5, 0)]),
    ("A-A co-moving along x at speed 0.5, sep 6.0 (zero relative velocity)", 0.012, T3,
     [("A", 2.0, 5.0, 0.5, 0), ("A", 8.0, 5.0, 0.5, 0)]),
    ("A-C head-on approach, speed 0.5 each, sep 6.0 (mixed-species control for 002)", 0.012, T3,
     [("A", 2.0, 5.0, 0.5, 0), ("C", 8.0, 5.0, -0.5, 0)]),
    ("C-C head-on approach, speed 0.5 each, sep 6.0", 0.012, T3,
     [("C", 2.0, 5.0, 0.5, 0), ("C", 8.0, 5.0, -0.5, 0)]),
    ("B-B head-on approach, speed 0.5 each, sep 6.0", 0.012, T3,
     [("B", 2.0, 5.0, 0.5, 0), ("B", 8.0, 5.0, -0.5, 0)]),
    ("A-A head-on approach, speed 0.25 each, sep 6.0 (speed dependence for 002)", 0.012, T3,
     [("A", 2.0, 5.0, 0.25, 0), ("A", 8.0, 5.0, -0.25, 0)]),
    ("A-A at rest, vertical, sep 6.0 (orientation control)", 0.012, T3,
     [("A", 5.0, 2.0, 0, 0), ("A", 5.0, 8.0, 0, 0)]),
    ("B-C at sep 2.5 horizontal, C moving +0.3 along y, T 30 (repeat of r1/011 with different geometry)", 0.03, 30.0,
     [("B", 3.5, 3.0, 0, 0), ("C", 6.0, 3.0, 0, 0.3)]),
    ("Three mixed A,C,B equilateral triangle side 2.5, moving, T 10", 0.02, 10.0,
     [("A", 2.5, 3.0, 0.2, 0), ("C", 5.0, 3.0, -0.1, 0), ("B", 3.75, 5.165, 0, -0.2)]),
    ("Four mixed A,C,B,A square side 2.5, small velocities, T 10", 0.02, 10.0,
     [("A", 3.75, 3.75, 0.1, 0), ("C", 6.25, 3.75, 0, 0.1), ("B", 6.25, 6.25, -0.1, 0), ("A", 3.75, 6.25, 0, -0.1)]),
    ("Eight mixed counter-streaming, two rows, in-row spacing 2.2, row spacing 2.5, speed 0.2, T 5", 0.02, 5.0,
     [("A", 1.5, 3.5, 0.2, 0), ("C", 3.7, 3.5, 0.2, 0), ("B", 5.9, 3.5, 0.2, 0), ("A", 8.1, 3.5, 0.2, 0),
      ("C", 1.5, 6.0, -0.2, 0), ("B", 3.7, 6.0, -0.2, 0), ("A", 5.9, 6.0, -0.2, 0), ("C", 8.1, 6.0, -0.2, 0)]),
    ("Four A,C,B,A square side 1.2 at rest, T 5 (close-range crowd)", 0.02, 5.0,
     [("A", 4.4, 4.4, 0, 0), ("C", 5.6, 4.4, 0, 0), ("B", 5.6, 5.6, 0, 0), ("A", 4.4, 5.6, 0, 0)]),
]
pre = {}
for k, (note, bar, T, parts) in enumerate(RUNS, start=1):
    rid = f"{DATE}/{RND}/{LAB}/{k:03d}"
    dt = round(T / 2000, 9)
    setup = {"particles": [{"species": s, "pos": [x, y], "vel": [vx, vy]} for s, x, y, vx, vy in parts],
             "duration": T, "sample_dt": dt}
    n = len(parts)
    req = {"request_id": rid, "lab": LAB, "account": "research",
           "purpose": ("Round 3 pre-registered: " + note + ". Falsifier: full-run RMSE/L > %g, charge-mass model." % bar),
           "setup": setup, "instruments": ["tracker"]}
    dd = os.path.join(OUT, "requests", DATE, RND, LAB)
    os.makedirs(dd, exist_ok=True)
    fn = os.path.join(dd, f"{k:03d}.json")
    assert not os.path.exists(fn), "id already used"
    with open(fn, "w") as f:
        json.dump(req, f, indent=2); f.write("\n")
    traj = cm.predict(setup)
    sparse = [[round(s["t"], 6)] + [p["pos"] for p in s["particles"]] for s in traj
              if abs(s["t"] / 0.5 - round(s["t"] / 0.5)) < 1e-6]
    pre[rid] = {"note": note, "cost": round(1 + K * n * T, 3), "falsifier_rmse_over_L": bar,
                "predicted_positions_every_0.5": sparse}
with open(os.path.join(OUT, "labs", LAB, "analysis", "prereg_round3_2026-12-14.json"), "w") as f:
    json.dump(pre, f, indent=1)
print("total cost", round(sum(v["cost"] for v in pre.values()), 3), "runs", len(pre))
