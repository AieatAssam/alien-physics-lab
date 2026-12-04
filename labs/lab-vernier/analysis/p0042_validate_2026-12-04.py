"""Validate P-0042 predictor against lab-vernier's close-range B-B pair runs (judge-style RMSE/L).

Domain check per run (claim domain: species B, r_range [0.95, 1.05], max_particles 2; duration is a predictor limit).
RMSE/L = sqrt(mean over samples, particles and x/y of squared error) / L.
Usage: python3 -I p0042_validate_2026-12-04.py <repo_root> <paper_model_path> [extra ids as rel/nnn ...]
"""
import importlib.util, json, math, os, sys

ROOT, MODEL = sys.argv[1], sys.argv[2]
EXTRA = sys.argv[3:]
spec = importlib.util.spec_from_file_location("p0042", MODEL)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

RUNS = [("2026-12-03/r1/lab-vernier", n) for n in ("001", "002", "003", "004")] + \
       [("2026-12-03/r2/lab-vernier", n) for n in ("001", "002", "003", "004")] + \
       [("2026-12-03/r3/lab-vernier", n) for n in ("001", "002", "003")]
for x in EXTRA:
    rel, n = x.rsplit("/", 1)
    RUNS.append((rel, n))

rmses = []
for rel, n in RUNS:
    rq = json.load(open(os.path.join(ROOT, "requests", rel, f"{n}.json")))
    rs = json.load(open(os.path.join(ROOT, "results", rel, f"{n}.json")))
    p = rq["setup"]["particles"]
    in_dom = (len(p) == 2 and all(q["species"] == "B" for q in p) and
              0.95 <= math.dist(p[0]["pos"], p[1]["pos"]) <= 1.05)
    try:
        pred = m.predict(rq["setup"])
    except ValueError as e:
        print(rq["request_id"], "REFUSED:", e)
        continue
    assert len(pred) == len(rs["samples"]), (len(pred), len(rs["samples"]))
    se, cnt = 0.0, 0
    for a, b in zip(pred, rs["samples"]):
        assert abs(a["t"] - b["t"]) < 1e-9
        for qa, qb in zip(a["particles"], b["particles"]):
            for k in range(2):
                se += (qa["pos"][k] - qb["pos"][k]) ** 2
                cnt += 1
    rmse = math.sqrt(se / cnt) / 10.0
    rmses.append(rmse)
    r0 = math.dist(p[0]["pos"], p[1]["pos"])
    print(f"{rq['request_id']}: in_domain={in_dom} r0={r0:.4f} status={rs['status']} judged RMSE/L={rmse:.5f}")
print(f"n={len(rmses)} mean={sum(rmses)/len(rmses):.5f} max={max(rmses):.5f} min={min(rmses):.5f}")
print(f"3 x predicted_error(0.007) = 0.021; all below: {all(r <= 0.021 for r in rmses)}")
