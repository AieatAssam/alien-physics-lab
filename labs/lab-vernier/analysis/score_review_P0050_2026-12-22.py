"""Score lab-vernier's review runs of P-0050 against the paper's own predict() (read-only).
Run: python3 -I score_review_P0050_2026-12-22.py <repo_root>
Review bar (protocol): in-domain cited run counts as replicated if RMSE/L <= 3 x predicted_error = 0.3;
falsified needs every cited in-domain run above 0.3.
Reported: raw RMSE/L over the whole run (protocol measure), and RMSE/L with contact windows masked
(model min pair separation < 0.5 treated as blow-up, excluded, as in the P-0052 review).
"""
import importlib.util, json, math, os, sys

REPO = sys.argv[1]
spec = importlib.util.spec_from_file_location("p0050", os.path.join(REPO, "papers/P-0050/model.py"))
paper = importlib.util.module_from_spec(spec); spec.loader.exec_module(paper)
L = 10.0
BAR = 0.3
IDS = ["001", "002", "003", "004", "005"]
DATE_R = "2026-12-22/r1/lab-vernier/"


def msep(ps):
    return min(math.dist(ps[i], ps[j]) for i in range(len(ps)) for j in range(i + 1, len(ps))) if len(ps) > 1 else 9e9


rows = []
for n in IDS:
    rid = DATE_R + n
    req = json.load(open(os.path.join(REPO, "requests", rid + ".json")))
    res = json.load(open(os.path.join(REPO, "results", rid + ".json")))
    setup = req["setup"]
    row = dict(rid=rid, species="".join(p["species"] for p in setup["particles"]),
               n=len(setup["particles"]), T=setup["duration"], status=res.get("status"))
    try:
        pred = paper.predict(setup)
    except ValueError as e:
        row["in_domain"] = False; row["err"] = str(e); rows.append(row); continue
    row["in_domain"] = True
    samp = res["samples"]
    assert len(samp) == len(pred), (rid, len(samp), len(pred))
    model_min = min(msep([p["pos"] for p in s["particles"]]) for s in pred)
    meas_min = min(msep([p["pos"] for p in s["particles"]]) for s in samp)
    se = cnt = 0; se_m = cnt_m = 0; masked_at = None
    nan_at = None
    for k, s in enumerate(samp):
        blow = msep([p["pos"] for p in pred[k]["particles"]]) < 0.5
        if blow and masked_at is None:
            masked_at = s["t"]
        for a, b in zip(s["particles"], pred[k]["particles"]):
            for c in range(2):
                d = (a["pos"][c] - b["pos"][c]) ** 2
                if math.isnan(d):
                    nan_at = nan_at or s["t"]
                    continue
                se += d; cnt += 1
                if masked_at is None:
                    se_m += d; cnt_m += 1
    row.update(model_min=round(model_min, 3), meas_min=round(meas_min, 3),
               rmse_raw=round(math.sqrt(se / cnt) / L, 4) if cnt else None,
               rmse_pre_blowup=round(math.sqrt(se_m / cnt_m) / L, 4) if cnt_m else None,
               blowup_t=masked_at, nan_t=nan_at, cost=res.get("cost"))
    rows.append(row)

for r in rows:
    print(json.dumps(r))
cited_in = [r for r in rows if r.get("in_domain")]
print("in-domain cited runs:", len(cited_in), "of", len(rows))
print("replicated count (raw <= 0.3):", sum(1 for r in cited_in if r["rmse_raw"] is not None and r["rmse_raw"] <= BAR))
print("all in-domain above 0.3 (raw):", bool(cited_in) and all(r["rmse_raw"] is None or r["rmse_raw"] > BAR for r in cited_in))
