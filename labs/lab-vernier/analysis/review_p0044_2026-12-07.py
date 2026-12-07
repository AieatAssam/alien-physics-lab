"""Score P-0044 (lab-a) predict() against Vernier round-1 review runs 023-030 (2026-12-07/r1).

Judged metric: RMSE over all particles, samples and both coordinates, divided by L = 10.
Null: same predict() with the K table set to zero (zero pair force), for scale.
Run with: python3 -I review_p0044_2026-12-07.py
"""
import importlib.util, json, math, os, sys

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
MODEL = os.path.join(ROOT, "papers/P-0044/model.py")
REQ = os.path.join(ROOT, "requests/2026-12-07/r1/lab-vernier")
RES = os.path.join(ROOT, "results/2026-12-07/r1/lab-vernier")
L = 10.0
BAR = 3 * 0.007

spec = importlib.util.spec_from_file_location("p0044", MODEL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
K_SAVE = mod.K_TAB


def predict_with(K, setup):
    mod.K_TAB = K
    try:
        return mod.predict(setup)
    finally:
        mod.K_TAB = K_SAVE


def rmse_over(pred, meas):
    se, n = 0.0, 0
    per_t = []
    for ps, ms in zip(pred, meas):
        e2 = 0.0
        for pp, mm in zip(ps["particles"], ms["particles"]):
            for k in range(2):
                d = pp["pos"][k] - mm["pos"][k]
                se += d * d
                e2 += d * d
                n += 1
        per_t.append(math.sqrt(e2 / (2 * len(ps["particles"]))))
    return math.sqrt(se / n) / L, per_t


def min_sep(samples):
    m = 1e9
    for s in samples:
        ps = s["particles"]
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                m = min(m, math.dist(ps[i]["pos"], ps[j]["pos"]))
    return m


rows = []
for rid in range(23, 31):
    name = f"{rid:03d}"
    req = json.load(open(os.path.join(REQ, name + ".json")))
    res = json.load(open(os.path.join(RES, name + ".json")))
    setup = req["setup"]
    parts = setup["particles"]
    r0 = [math.dist(parts[i]["pos"], parts[j]["pos"])
          for i in range(len(parts)) for j in range(i + 1, len(parts))]
    in_dom = all(5.0 - 1e-3 <= r <= 9.0 + 1e-3 for r in r0) and len(parts) <= 3 and all(p["species"] in "ABC" for p in parts)
    pred = predict_with(K_SAVE, setup)
    null = predict_with([0.0] * 5, setup)
    e, per_t = rmse_over(pred, res["samples"])
    e0, _ = rmse_over(null, res["samples"])
    # error growth: RMSE over first and second half of the run
    half = len(per_t) // 2
    e_first = math.sqrt(sum(x * x for x in per_t[:half]) / max(1, half)) / L
    e_second = math.sqrt(sum(x * x for x in per_t[half:]) / max(1, len(per_t) - half)) / L
    rows.append(dict(run=name, N=len(parts), species="".join(p["species"] for p in parts),
                     T=setup["duration"], r0_min=min(r0), r0_max=max(r0), in_domain=in_dom,
                     rmse_L=e, null_L=e0, first_half_L=e_first, second_half_L=e_second,
                     meas_min_sep=min_sep(res["samples"]), pred_min_sep=min_sep(pred),
                     pass_bar=e <= BAR, law_beats_null=e < e0, status=res["status"]))

print("run  N  spec  T     r0[min,max]      inDom  RMSE/L   null/L  1st_half 2nd_half  meas_minsep pred_minsep  <=0.021  beatsNull")
for r in rows:
    print(f"{r['run']} {r['N']}  {r['species']:<5} {r['T']:<5} [{r['r0_min']:.2f},{r['r0_max']:.2f}]  {str(r['in_domain']):<5}  "
          f"{r['rmse_L']:.5f}  {r['null_L']:.5f}  {r['first_half_L']:.5f}  {r['second_half_L']:.5f}  "
          f"{r['meas_min_sep']:.3f}       {r['pred_min_sep']:.3f}       {str(r['pass_bar']):<5}  {str(r['law_beats_null'])}")

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "review_p0044_2026-12-07.json"), "w") as f:
    json.dump(rows, f, indent=1)
