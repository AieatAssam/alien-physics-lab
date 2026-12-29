"""Pre-registered frozen-model predictions for 2026-12-29/r1 requests 001-006 (short-range pair table).
Run: python3 -I prereg_r1_2026-12-29.py <repo_root>   (writes prereg_r1_2026-12-29.json next to this file)
Bar (whole run, RMSE/L, tracker, pair not in contact): <= 0.024 frozen pair law holds at this separation;
> 0.05 the frozen law fails. Contact windows (min separation < 0.1) are reported, not scored (rule 10).
"""
import importlib.util, json, math, os, sys
REPO = sys.argv[1]
spec = importlib.util.spec_from_file_location("cm", os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)

SETUPS = {
  "001": dict(T=1.0, dt=0.0005, parts=[("A", [3.75, 5.0], [0, 0]), ("B", [6.25, 5.0], [0, 0])]),
  "002": dict(T=1.0, dt=0.0005, parts=[("A", [4.0, 5.0], [0, 0]), ("B", [6.0, 5.0], [0, 0])]),
  "003": dict(T=0.6, dt=0.0003, parts=[("A", [4.375, 5.0], [0, 0]), ("B", [5.625, 5.0], [0, 0])]),
  "004": dict(T=0.5, dt=0.00025, parts=[("A", [4.5, 5.0], [0, 0]), ("B", [5.5, 5.0], [0, 0])]),
  "005": dict(T=1.0, dt=0.0005, parts=[("A", [4.0, 5.0], [0, 0]), ("A", [6.0, 5.0], [0, 0])]),
  "006": dict(T=1.0, dt=0.0005, parts=[("B", [4.0, 5.0], [0, 0]), ("B", [6.0, 5.0], [0, 0])]),
}
out = {}
for k, s in SETUPS.items():
    setup = dict(particles=[{"species": sp, "pos": p, "vel": v} for sp, p, v in s["parts"]],
                 duration=s["T"], sample_dt=s["dt"])
    pred = cm.predict(setup)
    seps = [math.dist(q["particles"][0]["pos"], q["particles"][1]["pos"]) for q in pred]
    m = min(seps); tm = pred[seps.index(m)]["t"]
    t_contact = next((q["t"] for q, d in zip(pred, seps) if d < 0.3), None)
    window_end = t_contact if t_contact is not None else s["T"]
    out[k] = dict(score_window_end=window_end, species="".join(sp for sp, _, _ in s["parts"]), T=s["T"], sample_dt=s["dt"],
                  initial_sep=round(seps[0], 4), frozen_min_sep=round(m, 4), frozen_min_sep_t=tm,
                  frozen_final_sep=round(seps[-1], 4))
    print(k, out[k])
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "prereg_r1_2026-12-29.json"), "w"), indent=1)
