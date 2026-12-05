"""Discrimination check for the round-3 moving plan: size of the law's effect vs free flight (RMSE/L).

A config discriminates only if RMSE(law, free flight)/L is well above the pass bar 0.010.
Run with: python3 -I out/labs/lab-a/analysis/discrim_2026-12-05_r3.py
"""
import importlib.util
import json
import os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location(
    "m", os.path.join(ROOT, "out/labs/lab-a/analysis/make_2026-12-05_r3_moving.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

plan = json.load(open(os.path.join(ROOT, "out/labs/lab-a/analysis/predictions_2026-12-05_r3_moving.json")))["plan"]
seen = set()
for row in plan:
    if row["config"] in seen:
        continue
    seen.add(row["config"])
    parts, T, dt = row["parts"], row["T"], row["dt"]
    law = m.simulate(parts, T, dt, law=True)
    free = m.simulate(parts, T, dt, law=False)
    print(f"{row['config']:14s} law-vs-free-flight RMSE/L = {m.rmse_over_L(law, free):.4f}  (pass bar 0.010)")
