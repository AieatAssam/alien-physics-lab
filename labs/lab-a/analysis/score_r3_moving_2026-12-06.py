"""Score round-3 (2026-12-05) moving-particle runs against the pre-registered rules.

For each request in the plan: RMSE(pred_law, measured)/L and RMSE(free_flight, measured)/L.
Pass bar 0.010 per run; config refuted if >= 2 runs exceed 0.020.
Run: python3 -I out/labs/lab-a/analysis/score_r3_moving_2026-12-06.py
"""
import importlib.util
import json
import math
import os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location(
    "m", os.path.join(ROOT, "labs/lab-a/analysis/make_2026-12-05_r3_moving.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

plan = json.load(open(os.path.join(ROOT, "labs/lab-a/analysis/predictions_2026-12-05_r3_moving.json")))["plan"]


def measured(req_idx):
    res = json.load(open(os.path.join(ROOT, f"results/2026-12-05/r3/lab-a/{req_idx:03d}.json")))
    traj = []
    for s in res["samples"]:
        traj.append((s["t"], [list(p["pos"]) for p in sorted(s["particles"], key=lambda q: q["id"])]))
    return traj, res


rows = []
for row in plan:
    idx = int(row["request_id"].rsplit("/", 1)[1])
    meas, res = measured(idx)
    pred = m.simulate(row["parts"], row["T"], row["dt"], law=True)
    null = m.simulate(row["parts"], row["T"], row["dt"], law=False)
    assert len(meas) == len(pred), (idx, len(meas), len(pred))
    e_law = m.rmse_over_L(pred, meas)
    e_null = m.rmse_over_L(null, meas)
    rows.append((idx, row["config"], row["variant"], e_law, e_null, row["pred_min_sep"]))
    print(f"{idx:03d} {row['config']:14s} {row['variant']:7s} T={row['T']:<4} "
          f"law {e_law:.4f}  null {e_null:.4f}  pred_min_sep {row['pred_min_sep']:.3f}  "
          f"budget {res.get('budget_remaining')}  events {len(res.get('events', []))}")

print()
configs = {}
for r in rows:
    configs.setdefault(r[1], []).append(r)
for name, rs in configs.items():
    fails = sum(1 for r in rs if r[3] > 0.020)
    passes = sum(1 for r in rs if r[3] <= 0.010)
    disc = max(r[4] - r[3] for r in rs)
    print(f"{name:14s} runs {len(rs)}  pass(<=0.010) {passes}  >0.020 {fails}  "
          f"max(null-law) {disc:+.4f}  max law err {max(r[3] for r in rs):.4f}")
