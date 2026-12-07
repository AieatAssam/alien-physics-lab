"""Score review evidence 2026-12-07/r1/lab-keystone/001-007 against P-0044 predict().

Metric (judge-style): RMSE over all samples and particle coordinates, divided by L = 10.
Also reports: domain check (species, N, initial pair distances in [5, 9]), measured and
predicted minimum pair separation, first time a measured pair is below 5 and below 0.5,
and RMSE restricted to t <= 3 (the paper's own stated window), plus RMSE up to the first
measured pair-closing below 0.5 (the pre-contact window).

Run with: python3 -I score_p0044_review_2026_12_07.py
"""
import importlib.util, json, math, os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p44", os.path.join(ROOT, "papers/P-0044/model.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

L = 10.0
SPECIES = set(m.Q.keys())


def pair_dists(points):
    return [math.dist(points[i], points[j])
            for i in range(len(points)) for j in range(i + 1, len(points))]


def rmse_over(pairs):
    se = [(a - b) ** 2 for pa, pb in pairs for a, b in zip(pa, pb)]
    return math.sqrt(sum(se) / len(se)) / L if se else float("nan")


for k in range(1, 8):
    rid = f"2026-12-07/r1/lab-keystone/{k:03d}"
    req = json.load(open(os.path.join(ROOT, f"requests/2026-12-07/r1/lab-keystone/{k:03d}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/2026-12-07/r1/lab-keystone/{k:03d}.json")))
    setup = req["setup"]
    parts = setup["particles"]
    species = [p["species"] for p in parts]
    init = [p["pos"] for p in parts]
    init_d = pair_dists(init)
    in_dom = (all(s in SPECIES for s in species)
              and 1 <= len(parts) <= 3
              and all(5.0 - 1e-9 <= d <= 9.0 + 1e-9 for d in init_d))
    if res.get("status", "ok") != "ok" or "samples" not in res:
        print(rid, "no usable samples", res.get("status"))
        continue
    try:
        pred = m.predict(setup)
    except Exception as e:  # a refusal of an in-domain run counts as a failed replication
        print(rid, "predict refused:", e, "in_domain=", in_dom)
        continue

    pairs_all, pairs_w3, pairs_pre05 = [], [], []
    min_meas, min_pred = 1e9, 1e9
    t_first5 = t_first05 = None
    for ps, pp in zip(res["samples"], pred):
        t = ps["t"]
        meas = [p["pos"] for p in ps["particles"]]
        prd = [p["pos"] for p in pp["particles"]]
        for mp, pq in zip(meas, prd):
            pairs_all.append((mp, pq))
            if t <= 3.0 + 1e-9:
                pairs_w3.append((mp, pq))
        md = pair_dists(meas)
        pdd = pair_dists(prd)
        if md:
            min_meas = min(min_meas, min(md))
            if min(md) < 5.0 and t_first5 is None:
                t_first5 = t
            if min(md) < 0.5 and t_first05 is None:
                t_first05 = t
        if pdd:
            min_pred = min(min_pred, min(pdd))
        if t_first05 is None:
            pairs_pre05.extend(zip(meas, prd))

    rm_all = rmse_over(pairs_all)
    rm_w3 = rmse_over(pairs_w3) if pairs_w3 else float("nan")
    rm_pre = rmse_over(pairs_pre05) if pairs_pre05 else float("nan")
    verdict_bar = 3 * 0.007
    print(f"{rid} N={len(parts)} T={setup['duration']} species={''.join(species)} "
          f"init_dists={[round(d, 3) for d in init_d]} in_domain={in_dom}")
    print(f"    RMSE/L(all)={rm_all:.5f}  RMSE/L(t<=3)={rm_w3:.5f}  RMSE/L(pre-0.5-contact)={rm_pre:.5f}  "
          f"bar={verdict_bar:.3f}  {'ABOVE' if rm_all > verdict_bar else 'within'}")
    print(f"    min_meas_sep={min_meas:.3f}  min_pred_sep={min_pred:.3f}  "
          f"first_meas<5 at t={t_first5}  first_meas<0.5 at t={t_first05}  "
          f"cost={res.get('cost')}  budget_remaining={res.get('budget_remaining')}")
