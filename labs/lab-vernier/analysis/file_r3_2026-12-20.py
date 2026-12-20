"""File lab-vernier round 3, 2026-12-20 (research account) and write the pre-registration record.
Bars are fixed here, before any result exists. Run: python3 -I file_r3_2026-12-20.py <repo_root>
Writes out/requests/2026-12-20/r3/lab-vernier/00N.json and out/labs/lab-vernier/analysis/prereg_r3_2026-12-20.json.
"""
import importlib.util, json, math, os, sys
REPO = sys.argv[1]
OUT = os.path.join(REPO, "out")
spec = importlib.util.spec_from_file_location("cm", os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)
RDIR = os.path.join(OUT, "requests", "2026-12-20", "r3", "lab-vernier")
os.makedirs(RDIR, exist_ok=True)


def P(sp, pos, vel):
    return {"species": sp, "pos": [float(pos[0]), float(pos[1])], "vel": [float(vel[0]), float(vel[1])]}


def sub_times(parts, dur, dt, thr=2.0):
    pred = cm.predict({"particles": parts, "duration": dur, "sample_dt": dt})
    first, mn, tmn = None, 1e9, None
    for s in pred:
        ps = [p["pos"] for p in s["particles"]]
        d = min(math.dist(ps[i], ps[j]) for i in range(len(ps)) for j in range(i + 1, len(ps)))
        if d < mn:
            mn, tmn = d, s["t"]
        if first is None and d < thr:
            first = s["t"]
    return first, mn, tmn


RUNS = [
    dict(n="001", purpose="Pre-registered (grant design, filed on research account): A-C head-on at speed 3 from sep 4.0; sub-1.5 extension with flat K. Bars: pooled RMSE/L <= 0.02 over t <= 1.4; measured turnaround separation in [0.80, 0.90].",
         parts=[P("A", (3, 5), (3, 0)), P("C", (7, 5), (-3, 0))], dur=1.4, dt=0.005, window=None, turn_range=[0.80, 0.90]),
    dict(n="002", purpose="Pre-registered: A-C head-on at speed 2.5 from sep 4.0. Model turnaround sep 1.09. Bars: pooled RMSE/L <= 0.02 over t <= 1.0; turnaround separation in [1.0, 1.2].",
         parts=[P("A", (3, 5), (2.5, 0)), P("C", (7, 5), (-2.5, 0))], dur=1.0, dt=0.005, window=None, turn_range=[1.0, 1.2]),
    dict(n="003", purpose="Pre-registered: A-A pair at rest, sep 5.0, T 6 (same-species infall beyond T 2.5). Bar: RMSE/L <= 0.02 over the window to the model's first sub-2 separation (t 2.65); full-run error reported.",
         parts=[P("A", (3, 5), (0, 0)), P("A", (8, 5), (0, 0))], dur=6.0, dt=0.01, window="sub2", turn_range=None),
    dict(n="004", purpose="Pre-registered: C-C pair at rest, sep 5.0, T 6. Bar: RMSE/L <= 0.02 over the window to the model's first sub-2 separation (t 3.43); full-run reported.",
         parts=[P("C", (3, 5), (0, 0)), P("C", (8, 5), (0, 0))], dur=6.0, dt=0.01, window="sub2", turn_range=None),
    dict(n="005", purpose="Pre-registered: B-B pair at rest, sep 5.0, T 6. Bar: RMSE/L <= 0.02 over the window to the model's first sub-2 separation (t 4.49); full-run reported.",
         parts=[P("B", (3, 5), (0, 0)), P("B", (8, 5), (0, 0))], dur=6.0, dt=0.01, window="sub2", turn_range=None),
    dict(n="006", purpose="Pre-registered: moving mixed three-body, wall-free, T 10 (extends 2026-12-19/r3/003 to T 10). Model min pair sep 3.17 over the whole run. Bar: whole-run RMSE/L <= 0.02.",
         parts=[P("A", (1.5, 4), (0.2, 0)), P("C", (5.5, 4), (0, 0)), P("B", (9, 4), (-0.2, 0))], dur=10.0, dt=0.01, window=None, turn_range=None),
]

record = []
for r in RUNS:
    rid = f"2026-12-20/r3/lab-vernier/{r['n']}"
    setup = {"particles": r["parts"], "duration": r["dur"], "sample_dt": r["dt"]}
    req = {"request_id": rid, "lab": "lab-vernier", "account": "research", "purpose": r["purpose"],
           "setup": setup, "instruments": ["tracker"]}
    with open(os.path.join(RDIR, r["n"] + ".json"), "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")
    sub2, mn, tmn = sub_times(r["parts"], r["dur"], r["dt"])
    turn = None
    if r["turn_range"] is not None:
        pred = cm.predict(setup)
        turn = min(((math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"]), s["t"]) for s in pred))
    record.append({"request_id": rid, "T": r["dur"], "dt": r["dt"], "model_first_sub2": sub2,
                   "model_min_sep": round(mn, 4), "model_min_sep_t": tmn,
                   "turnaround_bar": r["turn_range"], "model_turnaround_sep_t": None if turn is None else [round(turn[0], 4), turn[1]],
                   "window_rule": "whole run" if r["window"] is None else "up to model first sub-2 time"})
with open(os.path.join(REPO, "out/labs/lab-vernier/analysis/prereg_r3_2026-12-20.json"), "w") as f:
    json.dump({"date": "2026-12-20", "round": 3, "bar": "PASS if pooled RMSE/L <= 0.02 over the window (window rule per run; "
               "whole run unless stated). Turnaround bars where given.", "runs": record}, f, indent=2)
    f.write("\n")
print(json.dumps(record, indent=1))
