"""Score lab-c round-3 sub-5 A-B runs (2026-12-06/r3/lab-c/001-003) against P-0043's law
with K clamped at its r=5 value below 5 (the H-sub5-K prediction recorded before data).

H-sub5-K rule (from NOTEBOOK, pre-registered 2026-12-06): if RMSE/L > 0.021 on two or
more runs, K below 5 is wrong and must be refit before any attractive claim.
Error = RMSE over particles, samples, coords of (pred - meas) / L, L = 10.

Also reports the recorded predicted min separation vs measured min separation.

Usage: python3 -I score_sub5_AB_r3_2026-12-07.py <repo_root>
"""
import importlib.util
import json
import math
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
L = 10.0
BAR = 0.021
RUNS = [("001", 4.0), ("002", 3.5), ("003", 3.0)]

spec = importlib.util.spec_from_file_location(
    "p0043", os.path.join(ROOT, "papers", "P-0043", "model.py"))
p0043 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p0043)

preds = json.load(open(os.path.join(ROOT, "out/labs/lab-c/analysis/predictions_sub5_AB_2026-12-06.json")))


def run(rid, sep):
    req = json.load(open(os.path.join(ROOT, "requests/2026-12-06/r3/lab-c", rid + ".json")))
    res = json.load(open(os.path.join(ROOT, "results/2026-12-06/r3/lab-c", rid + ".json")))
    assert res["request_id"] == f"2026-12-06/r3/lab-c/{rid}"
    parts = req["setup"]["particles"]
    pos = [p["pos"][:] for p in parts]
    vel = [p["vel"][:] for p in parts]
    sp = [p["species"] for p in parts]
    dt = req["setup"]["sample_dt"]
    n_s = int(round(req["setup"]["duration"] / dt))
    # K clamped at r=5 below 5 comes from the P-0043 table via its _k clamp.
    h = 0.002
    t = 0.0
    sq, n = 0.0, 0
    min_pred = float("inf")
    min_meas = float("inf")
    t_min_meas = None
    for i in range(n_s):
        target = round((i + 1) * dt, 9)
        while t < target - 1e-12:
            step = min(h, target - t)
            pos, vel = p0043._step(pos, vel, sp, step)
            t += step
        ms = res["samples"][i + 1]
        assert abs(ms["t"] - target) < 1e-9
        for k in range(2):
            for c in range(2):
                e = pos[k][c] - ms["particles"][k]["pos"][c]
                sq += e * e
                n += 1
        s_pred = math.dist(pos[0], pos[1])
        s_meas = math.dist(ms["particles"][0]["pos"], ms["particles"][1]["pos"])
        min_pred = min(min_pred, s_pred)
        if s_meas < min_meas:
            min_meas, t_min_meas = s_meas, target
    rmse = math.sqrt(sq / n) / L
    return {
        "run": rid, "sep": sep,
        "rmse_over_L": round(rmse, 4),
        "above_bar": rmse > BAR,
        "pred_min_sep_recorded": preds[rid]["pred_min_sep"],
        "pred_min_sep_recomputed": round(min_pred, 3),
        "pred_t_of_min": preds[rid]["t_of_min"],
        "meas_min_sep": round(min_meas, 3),
        "meas_t_of_min": t_min_meas,
    }


if __name__ == "__main__":
    rows = [run(r, s) for r, s in RUNS]
    for r in rows:
        print(json.dumps(r))
    n_above = sum(r["above_bar"] for r in rows)
    print(f"runs above bar: {n_above}/3 (bar {BAR})")
    print("H-sub5-K: " + ("REFUTED, refit K below 5" if n_above >= 2 else "not refuted"))
