"""Score P-0060 predict() against lab-vernier review runs 2027-01-02/r2 002-004.

Error uses the official definition (tools/editor.py traj_error): RMSE over matched (t, id)
pairs of the 2-D position error, divided by L = 10. Also reports t <= 2 error and the model's
own minimum predicted pair separation (a property of the model, not a measurement).
Also rescores the P-0059 runs 101-103 with the same definition, for the record.
Usage: python3 -I score_p0060_review_2027-01-02.py <repo_root>
"""
import importlib.util, itertools, json, math, os, sys

root = sys.argv[1]
L = 10.0


def load_model(paper):
    spec = importlib.util.spec_from_file_location(paper, os.path.join(root, f"papers/{paper}/model.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def score(mod, date, n, tag):
    base = os.path.join(root, f"results/{date}/r2/lab-vernier")
    req = json.load(open(os.path.join(root, f"requests/{date}/r2/lab-vernier/{n:03d}.json")))
    res = json.load(open(os.path.join(base, f"{n:03d}.json")))
    setup = req["setup"]
    pred = mod.predict(setup)
    table = {round(s["t"], 9): {p["id"]: p["pos"] for p in s["particles"]} for s in pred}
    sq_all, c_all, sq2, c2 = 0.0, 0, 0.0, 0
    for s in res["samples"]:
        t = round(s["t"], 9)
        row = table.get(t, {})
        for p in s["particles"]:
            q = row.get(p["id"])
            if q is None:
                continue
            d2 = (q[0] - p["pos"][0]) ** 2 + (q[1] - p["pos"][1]) ** 2
            sq_all += d2; c_all += 1
            if t <= 2.0 + 1e-9:
                sq2 += d2; c2 += 1
    minsep = min(math.dist(s["particles"][i]["pos"], s["particles"][j]["pos"])
                 for s in pred for i, j in itertools.combinations(range(len(s["particles"])), 2))
    return {
        "tag": tag, "rid": f"{date}/r2/lab-vernier/{n:03d}", "N": len(setup["particles"]),
        "species": "".join(p["species"] for p in setup["particles"]), "T": setup["duration"],
        "samples_measured": len(res["samples"]), "samples_pred": len(pred),
        "full_rmse_over_L": round(math.sqrt(sq_all / c_all) / L, 4),
        "t<=2_rmse_over_L": round(math.sqrt(sq2 / c2) / L, 4) if c2 else None,
        "pred_min_pair_sep": round(minsep, 3), "cost": res.get("cost"),
    }


if __name__ == "__main__":
    p60 = load_model("P-0060")
    for n in (2, 3, 4):
        print(json.dumps(score(p60, "2027-01-02", n, "P-0060")))
    p59 = load_model("P-0059")
    for n in (101, 102, 103):
        print(json.dumps(score(p59, "2027-01-01", n, "P-0059 rescore")))
