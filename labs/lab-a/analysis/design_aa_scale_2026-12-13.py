"""Pre-registration (lab-a, 2026-12-13), written BEFORE the data of requests 2026-12-13/r3/lab-a/001-004.
Fresh-radius test of the A-A magnitude scale s. Designs: A-A circular pairs (table-circular speeds, s=1),
COM at (5,5). Runs 001-002: r0 5.5 horizontal, repeats. Runs 003-004: r0 7.5 diagonal, repeats.
Predictions (RMSE/L vs the law with s=0.99 and with s=1.00, T30, tracker dt 0.05) are written to
predictions_aa_scale_2026-12-13.json.
Pre-registered reading: s=0.99 is supported if BOTH repeats of each design are <= 0.02 RMSE/L at T30.
s=0.99 is refuted if BOTH repeats of a design are > 0.03. s=1.00 is refuted if both repeats of a design are <= 0.03.
Anything between (one repeat in 0.02-0.03, or a mismatch between repeats) is 'unresolved', not a pass.
Run: python3 -I design_aa_scale_2026-12-13.py"""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
here = os.path.join(ROOT, "out/labs/lab-a/analysis")
spec = importlib.util.spec_from_file_location("diag", os.path.join(ROOT, "labs/lab-a/analysis/diag_bb_window_2026-12-11.py"))
diag = importlib.util.module_from_spec(spec); spec.loader.exec_module(diag)
L = 10.0

def circ_setup(r0, orient):
    K = diag.K(r0)
    v = math.sqrt(2 * K / r0 ** 1.5) / 2          # per-particle speed, table circular condition
    ux, uy = (1.0, 0.0) if orient == "h" else (1 / math.sqrt(2), 1 / math.sqrt(2))
    p1 = [5.0 - ux * r0 / 2, 5.0 - uy * r0 / 2]; p2 = [5.0 + ux * r0 / 2, 5.0 + uy * r0 / 2]
    tx, ty = -uy, ux                              # tangential unit vector
    return {"particles": [
        {"species": "A", "pos": [round(p1[0], 6), round(p1[1], 6)], "vel": [round(-tx * v, 6), round(-ty * v, 6)]},
        {"species": "A", "pos": [round(p2[0], 6), round(p2[1], 6)], "vel": [round(tx * v, 6), round(ty * v, 6)]}],
        "duration": 30.0, "sample_dt": 0.05}

DESIGNS = {"001": (5.5, "h"), "002": (5.5, "h"), "003": (7.5, "d"), "004": (7.5, "d")}
out = {}
def scaled(req, s):
    saved = list(diag.K_TAB); diag.K_TAB = [k * s for k in saved]
    try: return diag.run(req)
    finally: diag.K_TAB = saved

for n, (r0, o) in DESIGNS.items():
    setup = circ_setup(r0, o)
    req = {"setup": setup}
    base = scaled(req, 1.0)
    rows = {}
    for s in [0.99, 1.00]:
        law = scaled(req, s)
        # predicted RMSE/L of law s vs s=1 base over T30 (ratio of model difference, for scale only)
        # the relevant prediction is each model's own trajectory; report separation range and final positions
        rows[f"s={s:.2f}"] = {"final_pos0": [round(x, 4) for x in law[30.0][0]],
                              "sep_min": round(min(math.dist(p[0], p[1]) for p in law.values()), 3),
                              "sep_max": round(max(math.dist(p[0], p[1]) for p in law.values()), 3)}
    out[n] = {"r0": r0, "orient": o, "setup": setup, "predictions": rows}
    print(n, r0, o, rows)
json.dump(out, open(os.path.join(here, "predictions_aa_scale_2026-12-13.json"), "w"), indent=1)
