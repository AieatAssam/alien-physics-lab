"""Inventory lab-a runs with results and score P-0051 / P-0052 / P-0050 predict() on in-domain runs.
Domain test per judge rule: species in list, n <= max_particles, every initial pair distance in r_range.
RMSE/L = sqrt(sum sq. position error / (2 * samples)) / 10, samples t <= 'upto'.
Run: python3 -I inventory_review_2026-12-21.py"""
import glob, importlib.util, json, math, os, sys
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
sys.setrecursionlimit(10000)

def load_model(pid):
    p = os.path.join(ROOT, f"papers/{pid}/model.py")
    spec = importlib.util.spec_from_file_location("m_" + pid.replace("-", "_"), p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.predict

PAPERS = {
    "P-0051": {"species": {"A", "C"}, "r": (1.5, 7.0), "n": 2},
    "P-0052": {"species": {"A", "B", "C"}, "r": (5.0, 9.0), "n": 4},
}

def in_domain(req, dom):
    parts = req["setup"]["particles"]
    if len(parts) > dom["n"]: return False
    if any(p["species"] not in dom["species"] for p in parts): return False
    lo, hi = dom["r"]
    for i in range(len(parts)):
        for j in range(i + 1, len(parts)):
            d = math.dist(parts[i]["pos"], parts[j]["pos"])
            if not (lo - 1e-9 <= d <= hi + 1e-9): return False
    return True

def rmse_l(pred_samples, meas, upto=None):
    pm = {round(s["t"], 9): [q["pos"] for q in sorted(s["particles"], key=lambda q: q["id"])] for s in pred_samples}
    s = c = 0.0
    for t, mm in meas.items():
        if upto is not None and t > upto + 1e-9: continue
        if t not in pm: continue
        for i in range(len(mm)):
            s += (pm[t][i][0] - mm[i][0]) ** 2 + (pm[t][i][1] - mm[i][1]) ** 2; c += 2
    return math.sqrt(s / c) / 10.0 if c else float("nan")

def main():
    models = {pid: load_model(pid) for pid in PAPERS}
    rows = []
    for rp in sorted(glob.glob(os.path.join(ROOT, "requests/*/r*/lab-a/*.json"))):
        rid = "/".join(rp.split("/")[-4:]).replace(".json", "")
        date, rnd, lab, nnn = rid.split("/")
        rs = os.path.join(ROOT, f"results/{date}/{rnd}/{lab}/{nnn}.json")
        if not os.path.exists(rs): continue
        req = json.load(open(rp)); res = json.load(open(rs))
        if "samples" not in res or not res["samples"]: continue
        meas = {round(s["t"], 9): [p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]}
        T = req["setup"]["duration"]
        sp = "".join(p["species"] for p in req["setup"]["particles"])
        vmax = max(math.hypot(*p["vel"]) for p in req["setup"]["particles"])
        row = {"rid": rid, "species": sp, "n": len(sp), "T": T, "dt": req["setup"]["sample_dt"], "vmax": round(vmax, 2),
               "acct": req["account"], "cites": req.get("cites_paper", "")}
        for pid, dom in PAPERS.items():
            if in_domain(req, dom):
                try:
                    pred = models[pid](req["setup"])
                    row[pid] = round(rmse_l(pred, meas), 4)
                    row[pid + "_T15"] = round(rmse_l(pred, meas, 15.0), 4)
                except Exception as e:
                    row[pid] = "ERR " + str(e)[:60]
        rows.append(row)
    for r in rows:
        if "P-0051" in r or "P-0052" in r:
            print(json.dumps(r))
    print("runs with results:", len(rows))

if __name__ == "__main__":
    main()
