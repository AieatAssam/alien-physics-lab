"""Design review-account evidence for P-0044 (lab-a, species A/B/C, N<=3, initial distances 5-9).
Writes requests to out/requests/2026-12-07/r1/lab-keystone/ and a pre-registration JSON.
Predictions come from P-0044 predict() (min separation, RMSE is judged after results)."""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p44", os.path.join(ROOT, "papers/P-0044/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

def P(s, x, y, vx, vy): return {"species": s, "pos": [x, y], "vel": [vx, vy]}
DESIGNS = [
 ("001", "A-C pair, head-on approach while repelled (q_A q_C < 0), r0 6.0, speeds 0.3, T 5", 5.0, 0.01,
  [P("A",2.0,5.0,0.3,0.0), P("C",8.0,5.0,-0.3,0.0)]),
 ("002", "A-B-C triangle, all moving, pair distances 5.2 to 5.5, T 5", 5.0, 0.01,
  [P("A",2.0,2.0,0.2,0.0), P("B",7.5,2.0,-0.2,0.0), P("C",4.75,6.5,0.0,-0.3)]),
 ("003", "B-C pair, co-moving at 0.4 along x, r0 5.5, T 5", 5.0, 0.01,
  [P("B",1.5,7.0,0.4,0.0), P("C",7.0,7.0,0.4,0.0)]),
 ("004", "C-C pair (attractive, q_C^2>0), one moving at 0.6 toward a rest particle, r0 5.5, T 5", 5.0, 0.01,
  [P("C",3.0,3.0,0.6,0.0), P("C",8.5,3.0,0.0,0.0)]),
 ("005", "A-C-A-like trio at r 5.2 to 6.0 (A,A,C), all moving, T 30 (long-duration edge test)", 30.0, 0.015,
  [P("A",2.0,5.0,0.0,0.3), P("A",8.0,5.0,0.0,-0.3), P("C",5.0,9.3,0.0,0.0)]),
 ("006", "A-C pair, both moving, r0 6.4, T 30 (long-duration edge test)", 30.0, 0.015,
  [P("A",3.0,3.0,0.2,0.2), P("C",8.0,7.0,0.0,0.0)]),
 ("007", "B-A-C trio, all moving, pair distances 5.5 to 5.8, T 5", 5.0, 0.01,
  [P("B",2.0,8.0,0.3,-0.3), P("A",7.5,8.0,-0.3,-0.2), P("C",4.5,3.0,0.0,0.0)]),
]
outdir = os.path.join(ROOT, "out/requests/2026-12-07/r1/lab-keystone")
os.makedirs(outdir, exist_ok=True)
prereg = {"written": "2026-12-07, before any result for these requests exists",
          "paper": "P-0044", "account": "review", "question": "Does P-0044 predict in-domain moving N<=3 runs with species C at T 5 (paper's window to 5 for A-C) and at T 30 (edge, outside the stated durations)?",
          "rules": "Judge rule: replicated if >=3 cited in-domain runs have RMSE/L <= 0.021; falsified only if every cited run is in domain and > 0.021; otherwise inconclusive.",
          "runs": []}
for num, purpose, T, dt, parts in DESIGNS:
    dists = [math.dist(parts[i]["pos"], parts[j]["pos"]) for i in range(len(parts)) for j in range(i+1, len(parts))]
    assert all(5.0 <= d <= 9.0 for d in dists), (num, dists)
    assert all(0 <= c <= 10 for p in parts for c in p["pos"]), num
    setup = {"particles": parts, "duration": T, "sample_dt": dt}
    assert abs(T / dt - round(T / dt)) < 1e-9 and round(T / dt) <= 2000
    samples = m.predict(setup)
    min_sep = min(math.dist(s["particles"][i]["pos"], s["particles"][j]["pos"]) for s in samples
                  for i in range(len(parts)) for j in range(i+1, len(parts)))
    cost = 1 + 0.02 * len(parts) * T
    req = {"request_id": f"2026-12-07/r1/lab-keystone/{num}", "lab": "lab-keystone", "account": "review",
           "purpose": "Review of P-0044 (lab-a, Plumbline): " + purpose + ".",
           "cites_paper": "P-0044", "setup": setup, "instruments": ["tracker"]}
    with open(os.path.join(outdir, f"{num}.json"), "w") as f:
        json.dump(req, f, indent=2); f.write("\n")
    prereg["runs"].append({"id": req["request_id"], "N": len(parts), "T": T, "init_dists": [round(d, 3) for d in dists],
                           "P44_min_sep_pred": round(min_sep, 3), "cost_est": round(cost, 2)})
    print(num, "N", len(parts), "T", T, "init", [round(d,2) for d in dists], "pred min sep", round(min_sep,3), "cost", round(cost,2))
print("total est cost", round(sum(r["cost_est"] for r in prereg["runs"]), 2))
with open(os.path.join(ROOT, "out/labs/lab-keystone/analysis/prereg_2026-12-07_review_P0044.json"), "w") as f:
    json.dump(prereg, f, indent=2); f.write("\n")
