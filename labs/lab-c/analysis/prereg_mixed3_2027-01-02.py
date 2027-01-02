"""Pre-registered law C pair-sum predictions for two mixed-species 3-particle moving configurations with a sub-1 closest pair.

Written 2027-01-02 (round 3) BEFORE the requests are filed. Law C = standing law in the notebook: pair-summed
s(r) q_i q_j K(r)/r^2.5 with floor r 0.5, no three-body term, RK4 step 0.001, specular walls at 0 and 10.

Configs (fixed here):
  M1: A (3.0, 5.0) v (+0.25, 0); C (3.9, 5.0) v (-0.25, 0); B (5.5, 7.0) v (0, -0.2). Closest pair A-C 0.9 (repulsive).
  M2: B (2.0, 2.0) v (+0.2, +0.1); C (2.9, 2.3) v (-0.1, -0.1); A (7.5, 7.5) v (-0.2, -0.2). Closest pair B-C ~0.95 (repulsive).
Duration 3.0, sample_dt 0.01 (the scored window is the whole run: 300 samples).

Pre-registered falsifiers (either fires => law C does not extend to this regime):
  RMSE/L over t <= 3 >= 0.03, or any particle > 0.3 from predicted at t = 3.
Pre-contact condition: the predicted minimum pair separation over t <= 3 must stay >= 0.8. If it does not, the run is not scored.

Usage: python3 -I prereg_mixed3_2027-01-02.py <repo_root> <out_dir>
"""
import json, math, os, sys

root, out_dir = sys.argv[1], sys.argv[2]
src = open(os.path.join(root, "labs/lab-c/analysis/nbody_pairlaw_stdlib.py")).read().replace("\nmain()\n", "\n")
ns = {}
exec(compile(src, "nb", "exec"), ns)
K0 = ns["K"]
ns["K"] = lambda r: min(1.0, 0.39 + 0.30 * r) * K0(r)
step, L = ns["step"], ns["L"]

CONFIGS = {
    "M1": {"sp": ["A", "C", "B"], "pos0": [[3.0, 5.0], [3.9, 5.0], [5.5, 7.0]], "vel0": [[0.25, 0.0], [-0.25, 0.0], [0.0, -0.2]]},
    "M2": {"sp": ["B", "C", "A"], "pos0": [[2.0, 2.0], [2.9, 2.3], [7.5, 7.5]], "vel0": [[0.2, 0.1], [-0.1, -0.1], [-0.2, -0.2]]},
}
DUR, DT, H = 3.0, 0.01, 0.001
summary = {}
for name, cfg in CONFIGS.items():
    sp, pos, vel = cfg["sp"], [list(p) for p in cfg["pos0"]], [list(v) for v in cfg["vel0"]]
    t = 0.0
    samples = [{"t": 0.0, "pos": [list(p) for p in pos]}]
    min_sep = math.inf
    for i in range(1, int(round(DUR / DT)) + 1):
        tg = i * DT
        while t < tg - 1e-12:
            hh = min(H, tg - t)
            pos, vel = step(pos, vel, hh, sp)
            t += hh
        samples.append({"t": round(tg, 9), "pos": [list(p) for p in pos]})
        for a in range(3):
            for b in range(a + 1, 3):
                min_sep = min(min_sep, math.dist(pos[a], pos[b]))
    out = {
        "status": "pre-registered before filing (2027-01-02 r3)",
        "config": name,
        "law": "standing law C, pair-summed, no three-body term",
        "setup": {"species": sp, "pos0": cfg["pos0"], "vel0": cfg["vel0"], "duration": DUR, "sample_dt": DT},
        "min_pair_sep_predicted": round(min_sep, 4),
        "falsifiers": ["RMSE/L (t <= 3) >= 0.03", "any particle > 0.3 from predicted at t = 3"],
        "pre_contact_rule": "predicted min pair sep over t <= 3 must be >= 0.8, else not scored",
        "scored_window_t_max": 3.0,
        "L": L,
        "samples": [{"t": s["t"], "pos": [[round(x, 6) for x in p] for p in s["pos"]]} for s in samples],
    }
    with open(os.path.join(out_dir, f"prereg_mixed3_{name}_2027-01-02.json"), "w") as f:
        json.dump(out, f)
    summary[name] = out["min_pair_sep_predicted"]
    print(name, "min pred sep", out["min_pair_sep_predicted"], "pred t=3", [[round(x, 3) for x in p] for p in samples[-1]["pos"]])
