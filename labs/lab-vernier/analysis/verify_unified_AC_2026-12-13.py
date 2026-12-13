"""Check the saved unified A-C parameters (unified_AC_params_2026-12-13.json) against every A-C run, at two RK4 steps.

Confirms the fitted law is not sensitive to the integrator step (fit used H = 0.005; P-0047 uses 0.002).
Usage: python3 verify_unified_AC_2026-12-13.py <repo root> <params json>
"""
import importlib.util
import json
import math
import os
import sys

import numpy as np

ROOT = sys.argv[1]
PARAMS = sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
sys.argv = [sys.argv[0], ROOT]  # the fit module reads ROOT from argv
spec = importlib.util.spec_from_file_location("fitmod", os.path.join(HERE, "fit_unified_AC_2026-12-13.py"))
fm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fm)

P = json.load(open(PARAMS))
theta = np.concatenate([[P["c_A"], P["c_C"]], np.array(P["K"], float)])
data = [fm.load(*k) for k in fm.RUNS]

for H in (0.005, 0.002):
    fm.H = H
    print(f"--- RK4 step H = {H}")
    print(f"{'pair':>4} {'sep0':>5} {'T':>5} {'t<=3':>8} {'t<=5':>8} {'t<=T':>8}")
    for sp, sep, T, r in fm.rmse_report(theta, data):
        print(f"{''.join(sorted(sp)):>4} {sep:5.2f} {T:5.1f} {r[3.0]:8.4f} {r[5.0]:8.4f} {r[T]:8.4f}")
