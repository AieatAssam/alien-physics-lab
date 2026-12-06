"""Pre-registration, lab-c (Nullius), 2026-12-06. Written and fixed BEFORE the runs exist.

Question: does the unchanged P-0036 pair law (no velocity term; mixed species; RK4 1e-3; specular walls)
predict MOVING particles over longer durations (T = 5), and where does its prediction stop being
trustworthy? The law predicts strong collapse of attractive A-B pairs (min separation below 1 at T 5 for
most slow starts), so each run has a SCORED WINDOW fixed here by the law's own prediction:
  window end = first time the predicted min pair separation < 2.5 OR a predicted coordinate is
  outside [1, 9] (wall clearance). Data after the window end is recorded but not scored.
Usage: python3 -I prereg_long_moving_2026-12-06.py <repo_root> <prereg_module_path>
Writes requests to out/requests/2026-12-06/r1/lab-c/ and predictions JSON next to this script.
Rule (fixed):
  per-run RMSE/L over the scored window (all particles, both coordinates, t > 0), bar 0.021.
  SUPPORTED: at least 5 of 6 scored runs within bar, each scored window >= 1.5 time units.
  REFUTED: at least 3 of 6 above bar. Else INCONCLUSIVE.
  Force-matters check: law vs free flight differs by RMSE/L >= 0.012 on at least 4 runs in the window.
"""
import importlib.util, json, math, os, sys

repo, prereg_path = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("prereg", prereg_path)
pr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pr)
here = os.path.dirname(os.path.abspath(__file__))
DT = 0.05
T = 5.0


def tri(c, side, w):
    R = side / math.sqrt(3)
    angs = [math.pi / 2, math.pi / 2 + 2 * math.pi / 3, math.pi / 2 + 4 * math.pi / 3]
    pos = [[c[0] + R * math.cos(a), c[1] + R * math.sin(a)] for a in angs]
    vel = [[-w * (p[1] - c[1]), w * (p[0] - c[0])] for p in pos]
    return pos, vel


TRI_A = tri([5.0, 5.0], 4.5, 0.4)
DESIGNS = [
    {"id": "001", "name": "A-B perpendicular, speed 1.0, sep 4.0", "sp": ["A", "B"],
     "pos": [[3.0, 5.0], [7.0, 5.0]], "vel": [[0.0, 1.0], [0.0, -1.0]]},
    {"id": "002", "name": "A-B perpendicular, speed 0.5, sep 4.0 (collapse onset)", "sp": ["A", "B"],
     "pos": [[3.0, 5.0], [7.0, 5.0]], "vel": [[0.0, 0.5], [0.0, -0.5]]},
    {"id": "003", "name": "A-C, repulsive, at rest on y, sep 3.5", "sp": ["A", "C"],
     "pos": [[5.0, 3.25], [5.0, 6.75]], "vel": [[0.0, 0.0], [0.0, 0.0]]},
    {"id": "004", "name": "B-C, repulsive, slow opposed, sep 3.5", "sp": ["B", "C"],
     "pos": [[5.0, 3.25], [5.0, 6.75]], "vel": [[0.2, 0.0], [-0.2, 0.0]]},
    {"id": "005", "name": "A-B-C rotating triangle side 4.5, w 0.4", "sp": ["A", "B", "C"],
     "pos": TRI_A[0], "vel": TRI_A[1]},
    {"id": "006", "name": "A-C-B tri, co-moving pairs, sep 4.0", "sp": ["A", "C", "B"],
     "pos": [[3.0, 3.0], [7.0, 3.0], [5.0, 6.46]], "vel": [[0.0, 0.5], [0.0, 0.5], [0.0, 0.5]]},
]


def window_end(law, msep_series_fn):
    """first sample time at which predicted min separation < 2.5 or coordinate outside [1,9]."""
    for s in law:
        if s["t"] <= 0:
            continue
        p = s["pos"]
        mins = min(math.dist(p[i], p[j]) for i in range(len(p)) for j in range(i + 1, len(p)))
        if mins < 2.5 or any(c < 1.0 or c > 9.0 for q in p for c in q):
            return s["t"]
    return law[-1]["t"]


out = {}
for d in DESIGNS:
    law, msep = pr.rk4_run(d["pos"], d["vel"], d["sp"], True, T=T, dt=DT)
    free, _ = pr.rk4_run(d["pos"], d["vel"], d["sp"], False, T=T, dt=DT)
    tend = window_end(law, None)
    d["window_end"] = tend
    out[d["id"]] = {"name": d["name"], "species": d["sp"], "T": T, "scored_window_end": tend,
                    "pred_min_sep_full_run": round(msep, 4), "law": law, "free": free}
    print(f"{d['id']} {d['name']}: scored window to t={tend:.2f}; full-run predicted min sep {msep:.3f}")

with open(os.path.join(here, "prereg_long_moving_predictions_2026-12-06.json"), "w") as fh:
    json.dump({"rule": __doc__.split("Rule (fixed):")[1].strip(), "runs": out}, fh)

req_dir = os.path.join(repo, "out", "requests", "2026-12-06", "r1", "lab-c")
os.makedirs(req_dir, exist_ok=True)
for d in DESIGNS:
    parts = [{"species": s, "pos": [round(x, 6) for x in p], "vel": [round(v, 6) for v in vv]}
             for s, p, vv in zip(d["sp"], d["pos"], d["vel"])]
    req = {
        "request_id": f"2026-12-06/r1/lab-c/{d['id']}",
        "lab": "lab-c",
        "account": "research",
        "purpose": ("Pre-registered moving-particle test, longer T (lab-c, 2026-12-06): " + d["name"] +
                    ". Scored window fixed by the P-0036 law's prediction. Tracker only."),
        "setup": {"particles": parts, "duration": T, "sample_dt": DT},
        "instruments": ["tracker"],
    }
    with open(os.path.join(req_dir, d["id"] + ".json"), "w") as fh:
        json.dump(req, fh, indent=2)
print("wrote", len(DESIGNS), "requests to", req_dir)
