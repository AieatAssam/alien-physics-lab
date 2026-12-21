"""Score lab-vernier's review runs of P-0052 against the paper's own predict() (read-only).
Run: python3 -I score_review_P0052_2026-12-21.py <repo_root>
Pre-registered (NOTEBOOK, "Review plan: P-0052"):
  - clean run: no model pair within 2.5 during the run (c1, bound 0.12, review bar 3 x 0.12 = 0.36)
  - contact run: some model pair within 2.5 (scored under c2, bound 0.4, review bar 1.2); not counted against c1
  - contact windows (model separation < 0.5) are excluded as blow-up, reported separately
"""
import importlib.util, json, math, os, sys

REPO = sys.argv[1]
spec = importlib.util.spec_from_file_location("p0052", os.path.join(REPO, "papers/P-0052/model.py"))
paper = importlib.util.module_from_spec(spec); spec.loader.exec_module(paper)
L = 10.0
IDS = ["001", "002", "003", "004"]
DATE_R = "2026-12-21/r2/lab-vernier/"


def msep(ps):
    return min(math.dist(ps[i], ps[j]) for i in range(len(ps)) for j in range(i + 1, len(ps)))


rows = []
for n in IDS:
    rid = DATE_R + n
    req = json.load(open(os.path.join(REPO, "requests", rid + ".json")))
    res = json.load(open(os.path.join(REPO, "results", rid + ".json")))
    setup = req["setup"]
    assert res["status"] == "ok", rid
    pred = paper.predict(setup)           # raises if outside the claim's domain
    samp = res["samples"]
    assert len(samp) == len(pred), (rid, len(samp), len(pred))
    # model min separation over the run (for clean/contact classification)
    model_min = min(msep([p["pos"] for p in s["particles"]]) for s in pred)
    meas_min = min(msep([p["pos"] for p in s["particles"]]) for s in samp)
    # blow-up mask: model separations below 0.5 excluded
    def pooled(mask_contact_blowup=True):
        se = cnt = 0
        for k, s in enumerate(samp):
            if mask_contact_blowup and msep([p["pos"] for p in pred[k]["particles"]]) < 0.5:
                break
            for a, b in zip(s["particles"], pred[k]["particles"]):
                for c in range(2):
                    se += (a["pos"][c] - b["pos"][c]) ** 2; cnt += 1
        return (math.sqrt(se / cnt) / L if cnt else float("nan")), (cnt // 8 if cnt else 0)
    whole_raw = None
    se = cnt = 0
    for k, s in enumerate(samp):
        for a, b in zip(s["particles"], pred[k]["particles"]):
            for c in range(2):
                se += (a["pos"][c] - b["pos"][c]) ** 2; cnt += 1
    whole_raw = math.sqrt(se / cnt) / L
    masked, t_until = pooled(True)
    # first time model pair is below 1.0 and first time the model separation falls below 2.5
    t_sub25 = next((s["t"] for s in pred if msep([p["pos"] for p in s["particles"]]) < 2.5), None)
    t_sub05 = next((s["t"] for s in pred if msep([p["pos"] for p in s["particles"]]) < 0.5), None)
    # verdict per run
    kind = "clean" if t_sub25 is None else "contact"
    rows.append(dict(rid=rid, species="".join(p["species"] for p in setup["particles"]),
                     n=len(setup["particles"]), T=setup["duration"], model_min=round(model_min, 3),
                     meas_min=round(meas_min, 3), t_sub25=t_sub25, t_sub05=t_sub05, kind=kind,
                     rmse_raw=round(whole_raw, 4), rmse_masked=round(masked, 4), cost=res["cost"]))
for r in rows:
    print(json.dumps(r))
c1_pass = [r for r in rows if r["kind"] == "clean" and r["rmse_masked"] <= 0.36]
c1_fail = [r for r in rows if r["kind"] == "clean" and r["rmse_masked"] > 0.36]
c2_pass = [r for r in rows if r["rmse_masked"] <= 1.2]
print("clean runs:", sum(r["kind"] == "clean" for r in rows), "c1 <=0.36:", len(c1_pass), "c1 >0.36:", len(c1_fail))
print("c2 (all in-domain) <=1.2:", len(c2_pass), "of", len(rows))
