"""Predicted difference between the flat-clamp table (P29) and the P-0037 nodes on the 16-body grid geometries.

Used to pre-register the T = 3 (r1/006-007) and T = 6 (grant) predictions. Run: python3 -I discriminate_2026-11-29.py <root> <site>
"""
import importlib.util
import math
import os
import sys

sys.path.insert(0, sys.argv[2])
import numpy as np  # noqa: E402

ROOT = sys.argv[1]
spec = importlib.util.spec_from_file_location("nb", os.path.join(ROOT, "out/labs/lab-a/analysis/nbody_charge_2026-11-29.py"))
nb = importlib.util.module_from_spec(spec)
os.environ["KTAB"] = "P29"
sys.argv = [sys.argv[0], ROOT, sys.argv[2]]
spec.loader.exec_module(nb)

def run(table, species, x0, T):
    nb.R_TAB, nb.K_TAB = nb.TABLES[table]
    return nb.run_model(x0, species, T, 0.005)

def rms_diff(a, b):
    se = 0.0
    n = 0
    for pa, pb in zip(a, b):
        se += float(np.sum((np.array(pa) - np.array(pb)) ** 2))
        n += np.array(pa).size
    return math.sqrt(se / n) / 10.0

for pat, tag in [("CABCABCABCAABCAB", "019"), ("ABCABCABCABCABCA", "018")]:
    req = __import__("json").load(open(os.path.join(ROOT, "requests/2026-11-27/r3/lab-a", tag + ".json")))
    x0 = [p["pos"] for p in req["setup"]["particles"]]
    sp = [p["species"] for p in req["setup"]["particles"]]
    for T in (1.0, 3.0, 6.0):
        a = run("P29", sp, x0, T)
        b = run("P37", sp, x0, T)
        print("%s T=%.0f  RMS(P29 - P37)/L = %.4f" % (tag, T, rms_diff(a, b)))


def min_pair(traj):
    m = 1e9
    for p in traj:
        p = np.array(p)
        for i in range(len(p)):
            for j in range(i + 1, len(p)):
                m = min(m, math.dist(p[i], p[j]))
    return m


print("--- duration scan: min pair along the predicted trajectory (both tables), RMS(P29-P37)/L")
for pat, tag in [("CABCABCABCAABCAB", "019"), ("ABCABCABCABCABCA", "018")]:
    req = __import__("json").load(open(os.path.join(ROOT, "requests/2026-11-27/r3/lab-a", tag + ".json")))
    x0 = [p["pos"] for p in req["setup"]["particles"]]
    sp = [p["species"] for p in req["setup"]["particles"]]
    for T in (1.0, 1.5, 2.0):
        a = run("P29", sp, x0, T)
        b = run("P37", sp, x0, T)
        print("%s T=%.1f  min pair P29 %.2f  P37 %.2f  RMS(P29-P37)/L %.4f" % (tag, T, min_pair(a), min_pair(b), rms_diff(a, b)))
