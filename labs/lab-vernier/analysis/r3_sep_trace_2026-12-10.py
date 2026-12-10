"""Measured separation traces for round-3 batch 2026-12-09/r3/lab-vernier (two-body runs 001-007).
Prints measured pair separation at selected times, and the first sample where it falls below 0.6.
Stdlib + numpy."""
import json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from load_results import load
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
for rid in ["001", "002", "003", "004", "005", "006", "007"]:
    res = load(f"{ROOT}/results/2026-12-09/r3/lab-vernier/{rid}.json")
    t = res["t"]; a, b = res["pos"][0], res["pos"][1]
    sep = np.hypot(*(b - a).T)
    idx = [0, 10, 30, 60, 90, 110, 120]
    idx = [i for i in idx if i < len(t)]
    trace = " ".join(f"t{t[i]:.3f}:{sep[i]:.2f}" for i in idx)
    below = np.where(sep < 0.6)[0]
    first = f"first<0.6 at t={t[below[0]]:.3f}" if len(below) else "never<0.6"
    print(rid, trace, "|", first, "| min sep", round(float(sep.min()), 3), "at t", round(float(t[int(sep.argmin())]), 3))
