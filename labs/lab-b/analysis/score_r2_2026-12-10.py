"""Score round-2 (2026-12-10) lab-b runs 001-011.

Usage: python3 -I score_r2_2026-12-10.py <repo_root>
- 001-005 scored with lawlib (own pair law, flat K).
- 006-011 scored with P-0045 predict() (lab-a), loaded by file path.
RMSE/L = sqrt(mean squared position error over all particles and samples) / L.
"""
import importlib.util
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lawlib  # noqa: E402

root = sys.argv[1]
REQ = os.path.join(root, "requests/2026-12-10/r2/lab-b")
RES = os.path.join(root, "results/2026-12-10/r2/lab-b")
L = 10.0


def load_predict(path):
    spec = importlib.util.spec_from_file_location("paper_model", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.predict


def rmse_over_l(samples, pred_samples):
    se, n = 0.0, 0
    for s, p in zip(samples, pred_samples):
        for obs in s["particles"]:
            pp = p["particles"][obs["id"]]["pos"]
            dx = pp[0] - obs["pos"][0]
            dy = pp[1] - obs["pos"][1]
            se += dx * dx + dy * dy
            n += 2
    return math.sqrt(se / n) / L


def min_sep(samples):
    m, tm = float("inf"), None
    for s in samples:
        ps = s["particles"]
        for a in range(len(ps)):
            for b in range(a + 1, len(ps)):
                d = math.dist(ps[a]["pos"], ps[b]["pos"])
                if d < m:
                    m, tm = d, s["t"]
    return m, tm


def run_lawlib(req_path, res_path):
    d = json.load(open(req_path))
    res = json.load(open(res_path))
    parts = d["setup"]["particles"]
    pos0 = [p["pos"] for p in parts]
    vel0 = [p["vel"] for p in parts]
    sp = [p["species"] for p in parts]
    samples = res["samples"]
    times = [s["t"] for s in samples]
    pred = lawlib.simulate(pos0, vel0, sp, times, "flat")
    pred_samples = [{"t": t, "particles": [{"id": i, "pos": pp[i]} for i in range(len(pp))]}
                    for t, pp in zip(times, pred)]
    return samples, pred_samples


def run_paper(req_path, res_path, predict):
    d = json.load(open(req_path))
    res = json.load(open(res_path))
    setup = d["setup"]
    try:
        pred_samples = predict(setup)
    except Exception as e:  # out-of-domain or error: report
        return res["samples"], None, repr(e)
    return res["samples"], pred_samples, None


def rmse_window(samples, pred_samples, tmax):
    s2 = [s for s in samples if s["t"] <= tmax + 1e-9]
    p2 = [p for p in pred_samples if p["t"] <= tmax + 1e-9]
    return rmse_over_l(s2, p2)


def report(rid, samples, pred_samples, err, extra=""):
    ms, tm = min_sep(samples)
    if pred_samples is None:
        print(f"{rid}: predict() failed: {err}; min_sep_meas={ms:.3f} at t={tm}")
        return
    full = rmse_over_l(samples, pred_samples)
    t10 = rmse_window(samples, pred_samples, 10.0)
    t5 = rmse_window(samples, pred_samples, 5.0)
    print(f"{rid}: RMSE/L full={full:.4f}  t<=10={t10:.4f}  t<=5={t5:.4f}  "
          f"min_sep_meas={ms:.3f} (t={tm})  n_samp={len(samples)} {extra}")


if __name__ == "__main__":
    print("== lawlib (own law) on 001-005")
    for i in ["001", "002", "003", "004", "005"]:
        s, p = run_lawlib(f"{REQ}/{i}.json", f"{RES}/{i}.json")
        report(f"2026-12-10/r2/lab-b/{i}", s, p, None)

    print("== P-0045 predict() on 006-011")
    paper = os.path.join(root, "papers/P-0045/model.py")
    predict = load_predict(paper)
    for i in ["006", "007", "008", "009", "010", "011"]:
        s, p, e = run_paper(f"{REQ}/{i}.json", f"{RES}/{i}.json", predict)
        report(f"2026-12-10/r2/lab-b/{i}", s, p, e)

    print("== lawlib on 006-011 (cross-check)")
    for i in ["006", "007", "008", "009", "010", "011"]:
        s, p = run_lawlib(f"{REQ}/{i}.json", f"{RES}/{i}.json")
        report(f"2026-12-10/r2/lab-b/{i}", s, p, None)
