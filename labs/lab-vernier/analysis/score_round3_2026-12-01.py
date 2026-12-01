"""Score lab-vernier's own runs against the pairwise-superposition predictor (round 3, 2026-12-01).

Pure stdlib. Run with:  python3 -I score_round3_2026-12-01.py <repo_root> <rid> [<rid> ...]
Predictor: nbody_pairwise.py in this folder (B-B rho law, A-A table, RK4 step 0.001).
Error: RMSE over all samples and particles, both coordinates, of (predicted - measured), divided by L = 10.
Null: same statistic with particles held at their initial positions (zero force).
"""
import importlib.util
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("nb", os.path.join(HERE, "nbody_pairwise.py"))
nb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(nb)

L = 10.0


def rmse_over_L(pred_by_t, res):
    se, n = 0.0, 0
    for s in res["samples"]:
        t = round(s["t"], 9)
        for p in s["particles"]:
            q = pred_by_t[t][p["id"]]["pos"]
            se += (p["pos"][0] - q[0]) ** 2 + (p["pos"][1] - q[1]) ** 2
            n += 2
    return math.sqrt(se / n) / L


def score_run(repo, rid):
    req = json.load(open(os.path.join(repo, "requests", rid + ".json")))
    res = json.load(open(os.path.join(repo, "results", rid + ".json")))
    parts = req["setup"]["particles"]
    species = [p["species"] for p in parts]
    pos0 = [p["pos"] for p in parts]
    T = req["setup"]["duration"]
    dt = req["setup"]["sample_dt"]
    ts, ps, mins, ct = nb.run(species, pos0, T, dt)
    pred = {round(t, 9): {i: {"pos": ps[k][i]} for i in range(len(parts))} for k, t in enumerate(ts)}
    err = rmse_over_L(pred, res)
    init = {i: pos0[i] for i in range(len(parts))}
    null = rmse_over_L({round(s["t"], 9): {i: {"pos": init[i]} for i in init} for s in res["samples"]}, res)
    # RMSE over the pre-contact window only, for information
    return {
        "rid": rid,
        "N": len(parts),
        "species": "".join(sorted(set(species))),
        "T": T,
        "sample_dt": dt,
        "n_samples": len(res["samples"]),
        "pred_min_sep": round(min(mins), 4),
        "pred_contact_time": ct,
        "err_RMSE_over_L": round(err, 5),
        "null_RMSE_over_L": round(null, 5),
        "bar_0.021": "<=bar" if err <= 0.021 else ">bar",
        "null_vs_bar": "null>bar" if null > 0.021 else "null<=bar",
    }


if __name__ == "__main__":
    repo = sys.argv[1]
    for rid in sys.argv[2:]:
        print(json.dumps(score_run(repo, rid)))
