"""Score 2026-12-19/r3/lab-vernier 002-007 against the frozen charge-mass model (read-only).

Pre-registered bar (notebook, 2026-12-19 section): pooled RMSE/L over the window, where the window ends at the
first model pair separation below 2.0. PASS if RMSE/L <= 0.02. Also reports whole-run RMSE/L, the model's and
data's first sub-2 times, and the minimum model pair separation.

Run:  python3 -I score_r3_2026-12-19_batch.py <repo_root>
"""
import importlib.util
import json
import math
import os
import sys

REPO = sys.argv[1] if len(sys.argv) > 1 else "."
L = 10.0
MODEL_PATH = os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py")
RES_DIR = os.path.join(REPO, "results/2026-12-19/r3/lab-vernier")
REQ_DIR = os.path.join(REPO, "requests/2026-12-19/r3/lab-vernier")

spec = importlib.util.spec_from_file_location("cm", MODEL_PATH)
cm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cm)


def min_sep(parts_list):
    best = float("inf")
    for i in range(len(parts_list)):
        for j in range(i + 1, len(parts_list)):
            d = math.dist(parts_list[i], parts_list[j])
            best = min(best, d)
    return best


def score(name):
    req = json.load(open(os.path.join(REQ_DIR, name + ".json")))
    res = json.load(open(os.path.join(RES_DIR, name + ".json")))
    setup = req["setup"]
    pred = cm.predict(setup)
    samples = res["samples"]
    n = min(len(samples), len(pred))

    # model first sub-2 time and min separation over run
    model_first_sub2 = None
    model_min = float("inf")
    for s in pred:
        ps = [p["pos"] for p in s["particles"]]
        ms = min_sep(ps) if len(ps) > 1 else float("inf")
        model_min = min(model_min, ms)
        if model_first_sub2 is None and ms < 2.0:
            model_first_sub2 = s["t"]
    t_cut = model_first_sub2 if model_first_sub2 is not None else setup["duration"] + 1e-9

    # data first sub-2 (3-sample filter: 3 consecutive samples below 2)
    data_first_sub2 = None
    run = 0
    for s in samples:
        ps = [p["pos"] for p in s["particles"]]
        if len(ps) > 1 and min_sep(ps) < 2.0:
            run += 1
            if run >= 3 and data_first_sub2 is None:
                data_first_sub2 = s["t"]
        else:
            run = 0

    def pooled(tmax):
        se, cnt = 0.0, 0
        for k in range(n):
            if samples[k]["t"] > tmax + 1e-9:
                break
            ps = samples[k]["particles"]
            pp = pred[k]["particles"]
            for a, b in zip(ps, pp):
                for c in range(2):
                    se += (a["pos"][c] - b["pos"][c]) ** 2
                    cnt += 1
        return math.sqrt(se / cnt) / L if cnt else float("nan")

    return {
        "name": name,
        "duration": setup["duration"],
        "n": len(setup["particles"]),
        "species": "".join(p["species"] for p in setup["particles"]),
        "cost": res.get("cost"),
        "model_min_sep": round(model_min, 3),
        "model_first_sub2": model_first_sub2,
        "data_first_sub2": data_first_sub2,
        "t_cut": t_cut,
        "rmse_window": pooled(t_cut),
        "rmse_whole": pooled(setup["duration"]),
    }


if __name__ == "__main__":
    for nm in ["001", "002", "003", "004", "005", "006", "007"]:
        p = os.path.join(RES_DIR, nm + ".json")
        if not os.path.exists(p):
            print(nm, "missing")
            continue
        r = score(nm)
        verdict = "PASS" if r["rmse_window"] <= 0.02 else "FAIL"
        print(
            f"{nm} {r['species']:>4} T={r['duration']:<4} min_sep={r['model_min_sep']:<6} "
            f"model_sub2={r['model_first_sub2']} data_sub2={r['data_first_sub2']} "
            f"window_t<={r['t_cut']:.2f} RMSE/L win={r['rmse_window']:.4f} whole={r['rmse_whole']:.4f} {verdict}"
        )
