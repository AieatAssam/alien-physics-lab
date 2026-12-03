"""Score lab-a review runs for P-0040 and P-0041 (2026-12-03, round 2).

Judged RMSE/L = sqrt(mean over samples, particles, coords of (pred - meas)^2) / L, samples matched by t.
Zero-force null = same metric with every particle held at its initial position.
Run with: python3 -I score_review_P0040_P0041_2026-12-03.py
"""
import importlib.util
import json
import math
import sys
from pathlib import Path

REPO = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
L = 10.0
BAR_FACTOR = 3.0

RUNS = {
    "P-0040": ["2026-12-03/r1/lab-a/002", "2026-12-03/r1/lab-a/003",
               "2026-12-03/r1/lab-a/004", "2026-12-03/r1/lab-a/005"],
    "P-0041": ["2026-12-03/r1/lab-a/006", "2026-12-03/r1/lab-a/007",
               "2026-12-03/r1/lab-a/008"],
}


def load_model(paper):
    path = REPO / "papers" / paper / "model.py"
    spec = importlib.util.spec_from_file_location("model_" + paper.replace("-", "_"), path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def request_for(rid):
    p = REPO / "requests" / rid.split("/")[0] / rid.split("/")[1] / rid.split("/")[2] / (rid.split("/")[3] + ".json")
    return json.loads(p.read_text())


def result_for(rid):
    parts = rid.split("/")
    p = REPO / "results" / parts[0] / parts[1] / parts[2] / (parts[3] + ".json")
    return json.loads(p.read_text())


def rmse_over_L(pred_by_t, result):
    sq, n = 0.0, 0
    for s in result["samples"]:
        t = round(s["t"], 9)
        if t not in pred_by_t:
            continue
        pp = {q["id"]: q["pos"] for q in pred_by_t[t]["particles"]}
        for q in s["particles"]:
            pq = pp[q["id"]]
            for k in range(2):
                sq += (pq[k] - q["pos"][k]) ** 2
                n += 1
    return math.sqrt(sq / n) / L, n


def main():
    out_lines = []
    for paper, rids in RUNS.items():
        mod = load_model(paper)
        out_lines.append(f"== {paper}")
        for rid in rids:
            req = request_for(rid)
            res = result_for(rid)
            setup = req["setup"]
            if res["status"] != "ok":
                out_lines.append(f"{rid} status {res['status']}")
                continue
            try:
                pred = mod.predict(setup)
            except ValueError as e:
                out_lines.append(f"{rid} predict() refused: {e}")
                continue
            pred_by_t = {round(s["t"], 9): s for s in pred}
            judged, n = rmse_over_L(pred_by_t, res)
            # zero-force null: every particle stays at its initial position
            x0 = [p["pos"] for p in setup["particles"]]
            null = {}
            for s in pred:
                null[round(s["t"], 9)] = {"t": s["t"], "particles": [
                    {"id": k, "pos": x0[k]} for k in range(len(x0))]}
            null_rmse, _ = rmse_over_L(null, res)
            min_sep = min(
                min(math.dist(s["particles"][i]["pos"], s["particles"][j]["pos"])
                    for i in range(len(s["particles"])) for j in range(i + 1, len(s["particles"])))
                for s in pred[1:])
            n_part = len(setup["particles"])
            dists = [math.dist(setup["particles"][i]["pos"], setup["particles"][j]["pos"])
                     for i in range(n_part) for j in range(i + 1, n_part)]
            out_lines.append(
                f"{rid}  N={n_part} T={setup['duration']} dt={setup['sample_dt']} "
                f"init_sep=[{min(dists):.3f},{max(dists):.3f}] samples_matched={n} "
                f"judged_RMSE/L={judged:.5f} null_RMSE/L={null_rmse:.5f} "
                f"pred_min_sep={min_sep:.3f} bar={BAR_FACTOR * 0.007:.3f}"
            )
    print("\n".join(out_lines))


if __name__ == "__main__":
    main()
