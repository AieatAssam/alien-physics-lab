"""Full-run audit of every lab-keystone run with N <= 5, species in {A,B,C}, and all initial
pairwise distances inside [4, 9]. Model: P-0052 pair law with N_MAX lifted to 5 and the
separation guard lifted (probe). Metric: RMSE over all samples and particles / L (= 10),
over the whole run (no pre-contact window). Also records the measured minimum pair
separation over the run, and the predicted minimum, so contact regimes are visible.

Output: JSON lines to stdout, one per run, sorted by request id.
Run with: python3 -B -I audit_N5_domain4_9_2026-12-24.py > audit_N5_domain4_9_2026-12-24.jsonl
"""
import glob, importlib.util, json, math, os, sys

BASE = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p52", f"{BASE}/papers/P-0052/model.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.N_MAX = 5
m.DOM_LO, m.DOM_HI = 0.0, 100.0


def candidates():
    out = []
    for f in sorted(glob.glob(f"{BASE}/requests/*/r*/lab-keystone/*.json")):
        r = json.load(open(f))
        if r.get("account") == "review":
            continue
        res_path = f.replace("/requests/", "/results/", 1)
        if not os.path.exists(res_path):
            continue
        parts = r["setup"]["particles"]
        if not 1 <= len(parts) <= 5:
            continue
        if any(p["species"] not in "ABC" for p in parts):
            continue
        d = [math.dist(parts[i]["pos"], parts[j]["pos"]) for i in range(len(parts)) for j in range(i + 1, len(parts))]
        if not d or min(d) < 4.0 - 1e-9 or max(d) > 9.0 + 1e-9:
            continue
        out.append((r["request_id"], f, res_path))
    return out


def min_sep(points):
    return min(math.dist(points[i], points[j]) for i in range(len(points)) for j in range(i + 1, len(points)))


def main():
    for rid, rp, sp in candidates():
        req = json.load(open(rp))
        res = json.load(open(sp))
        try:
            pred = m.predict(req["setup"])
        except Exception as e:  # keep going, record the failure
            print(json.dumps({"request_id": rid, "error": str(e)}))
            sys.stdout.flush()
            continue
        se, cnt, meas_min, pred_min = 0.0, 0, 1e9, 1e9
        n = min(len(res["samples"]), len(pred))
        for ps, pp in zip(res["samples"][:n], pred[:n]):
            meas = {q["id"]: q["pos"] for q in ps["particles"]}
            meas_min = min(meas_min, min_sep([meas[i] for i in sorted(meas)]))
            pred_min = min(pred_min, min_sep([q["pos"] for q in pp["particles"]]))
            for q in pp["particles"]:
                mp = meas[q["id"]]
                se += (q["pos"][0] - mp[0]) ** 2 + (q["pos"][1] - mp[1]) ** 2
                cnt += 1
        rec = {
            "request_id": rid,
            "N": len(req["setup"]["particles"]),
            "species": "".join(p["species"] for p in req["setup"]["particles"]),
            "duration": req["setup"]["duration"],
            "sample_dt": req["setup"]["sample_dt"],
            "rmse_over_L": round(math.sqrt(se / (2 * cnt)) / 10.0, 5),
            "meas_min_sep": round(meas_min, 4),
            "pred_min_sep": round(pred_min, 4),
            "n_samples": n,
        }
        print(json.dumps(rec))
        sys.stdout.flush()


if __name__ == "__main__":
    main()
