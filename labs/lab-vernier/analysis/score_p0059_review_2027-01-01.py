"""Score P-0059 predict() against lab-vernier review runs 101-103 (r2, 2027-01-01).

Error = pooled RMSE over (sample, particle, coord) / L, L = 10. Uses the paper's model.py
unchanged (frozen copy read from the repo). Prints whole-run error, error at t <= 2,
and error restricted to t <= 4 for each run.
Usage: python3 -I score_p0059_review_2027-01-01.py <repo_root>
"""
import importlib.util, json, math, os, sys

root = sys.argv[1]
spec = importlib.util.spec_from_file_location("p0059", os.path.join(root, "papers/P-0059/model.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
L = 10.0
base = os.path.join(root, "results/2027-01-01/r2/lab-vernier")
req_base = os.path.join(root, "requests/2027-01-01/r2/lab-vernier")

def score(n):
    req = json.load(open(os.path.join(req_base, f"{n:03d}.json")))
    res = json.load(open(os.path.join(base, f"{n:03d}.json")))
    setup = req["setup"]
    pred = mod.predict(setup)
    pred_by_t = {round(s["t"], 6): s for s in pred}
    sq_all, cnt_all, sq2, c2, sq4, c4 = 0, 0, 0.0, 0, 0.0, 0
    worst = (0.0, None)
    for s in res["samples"]:
        t = round(s["t"], 6)
        if t not in pred_by_t:
            continue
        ps = pred_by_t[t]["particles"]
        for k, p in enumerate(s["particles"]):
            for c in range(2):
                d = ps[k]["pos"][c] - p["pos"][c]
                sq_all += d * d; cnt_all += 1
                if t <= 2.0 + 1e-9:
                    sq2 += d * d; c2 += 1
                if t <= 4.0 + 1e-9:
                    sq4 += d * d; c4 += 1
    samp_ok = len(res["samples"]) == len(pred)
    return {
        "id": n, "N": len(setup["particles"]),
        "species": "".join(p["species"] for p in setup["particles"]),
        "T": setup["duration"],
        "samples_measured": len(res["samples"]), "samples_pred": len(pred), "sample_count_match": samp_ok,
        "rmse_over_L_full": math.sqrt(sq_all / cnt_all) / L,
        "rmse_over_L_t<=2": math.sqrt(sq2 / c2) / L if c2 else None,
        "rmse_over_L_t<=4": math.sqrt(sq4 / c4) / L if c4 else None,
        "cost": res.get("cost"),
    }

if __name__ == "__main__":
    for n in (101, 102, 103):
        print(json.dumps(score(n)))
