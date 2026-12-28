"""Post-hoc scoring (lab-b, 2026-12-28). Research data only, not review evidence.
Usage: python3 -I score_grant_r3_2026-12-28.py <repo_root> <model.py> <out.json> <rid> [<rid> ...]
Error = sqrt(mean over particle-samples of squared 2-D error) / L, windows t<=2, t<=10, full.
"""
import importlib.util, json, math, sys, os

L = 10.0

def load(path):
    spec = importlib.util.spec_from_file_location("m", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

def rmse(pred, res, tmax=None):
    se = n = 0
    pmap_by_t = {round(s["t"], 6): s for s in pred}
    for smp in res["samples"]:
        if tmax is not None and smp["t"] > tmax + 1e-9:
            break
        ps = pmap_by_t[round(smp["t"], 6)]
        pm = {q["id"]: q["pos"] for q in ps["particles"]}
        for o in smp["particles"]:
            p = pm[o["id"]]
            se += (p[0] - o["pos"][0]) ** 2 + (p[1] - o["pos"][1]) ** 2
            n += 1
    return math.sqrt(se / n) / L if n else float("nan")

def min_pair_over_time(res):
    best = (1e9, None)
    for smp in res["samples"]:
        P = smp["particles"]
        for i in range(len(P)):
            for j in range(i + 1, len(P)):
                d = math.dist(P[i]["pos"], P[j]["pos"])
                if d < best[0]:
                    best = (d, smp["t"])
    return best

def main():
    root, model_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
    rids = sys.argv[4:]
    mod = load(model_path)
    rows = []
    for rid in rids:
        req = json.load(open(os.path.join(root, "requests", rid + ".json")))
        res = json.load(open(os.path.join(root, "results", rid + ".json")))
        setup = req["setup"]
        pred = mod.predict(setup)
        pos0 = [p["pos"] for p in setup["particles"]]
        r0 = min(math.dist(pos0[i], pos0[j]) for i in range(len(pos0)) for j in range(i + 1, len(pos0))) if len(pos0) > 1 else None
        vmax = max(math.hypot(*p["vel"]) for p in setup["particles"])
        md, mt = min_pair_over_time(res)
        rows.append({
            "rid": rid, "n": len(setup["particles"]), "species": "".join(p["species"] for p in setup["particles"]),
            "T": setup["duration"], "min_init_sep": None if r0 is None else round(r0, 3), "vmax": round(vmax, 3),
            "err_t2": round(rmse(pred, res, 2.0), 4), "err_t10": round(rmse(pred, res, 10.0), 4),
            "err_full": round(rmse(pred, res), 4), "min_measured_pair": round(md, 3), "t_min_pair": mt,
        })
    json.dump(rows, open(out_path, "w"), indent=1)
    for r in rows:
        print(r)

if __name__ == "__main__":
    main()
