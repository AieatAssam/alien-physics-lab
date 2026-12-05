"""Scorer for the pre-registered K-vs-exponent test (lab-c, 2026-12-05 r1, requests 001-012).

Imports the pre-registered functions unchanged from labs/lab-c/analysis/prereg_K_vs_exponent_2026-12-05.py
(window, grid, fit, rule). r0 is read from each request's own initial separation.
Run: python3 -I score_prereg_K_vs_exponent_2026-12-05.py <repo_root>
"""
import importlib.util
import json
import os
import sys

import numpy as np

REPO = sys.argv[1] if len(sys.argv) > 1 else "."
PREREG = os.path.join(REPO, "labs/lab-c/analysis/prereg_K_vs_exponent_2026-12-05.py")
spec = importlib.util.spec_from_file_location("prereg", PREREG)
pr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pr)

RES = os.path.join(REPO, "results/2026-12-05/r1/lab-c")
REQ = os.path.join(REPO, "requests/2026-12-05/r1/lab-c")


def load(path):
    with open(path) as f:
        return json.load(f)


rows = []
for i in range(1, 13):
    rid = f"{i:03d}"
    req = load(os.path.join(REQ, f"{rid}.json"))
    res = load(os.path.join(RES, f"{rid}.json"))
    parts = req["setup"]["particles"] if "setup" in req else req["particles"]
    p0, p1 = parts[0]["pos"], parts[1]["pos"]
    r0 = float(np.hypot(p1[0] - p0[0], p1[1] - p0[1]))
    t = np.array([s["t"] for s in res["samples"]])
    d = np.array([s["particles"][1]["pos"][0] - s["particles"][0]["pos"][0] for s in res["samples"]])
    d = np.abs(d)
    rows.append((rid, r0, t, d))

groups = {}
print(f"{'req':>4} {'r0':>6} {'n_fit':>6} {'K_p2.5':>8} {'K_p1.85':>8}")
for rid, r0, t, d in rows:
    k25, n = pr.fit_K(r0, 2.5, t, d)
    k185, _ = pr.fit_K(r0, 1.85, t, d)
    key = round(r0, 2)
    groups.setdefault(key, {"p25": [], "p185": []})
    groups[key]["p25"].append(k25)
    groups[key]["p185"].append(k185)
    print(f"{rid:>4} {r0:6.3f} {n:6d} {k25:8.3f} {k185:8.3f}")

print()
means = {}
for key in sorted(groups):
    m25 = float(np.nanmean(groups[key]["p25"]))
    m185 = float(np.nanmean(groups[key]["p185"]))
    means[key] = (m25, m185)
    print(f"group r0={key:.2f}: mean K p2.5 = {m25:.4f}, mean K p1.85 = {m185:.4f}")

g95, g100, g105 = sorted(means)[0], sorted(means)[1], sorted(means)[2]
mid25 = 0.5 * (means[g95][0] + means[g105][0])
ruleK_mid = abs(means[g100][0] - mid25) <= 0.05
ruleK_gap = (means[g105][0] - means[g95][0]) >= 0.15
ruleK = ruleK_mid and ruleK_gap

gap185 = abs(means[g105][1] - means[g95][1]) <= 0.05
mid_ok185 = abs(means[g100][1] - means[g95][1]) <= 0.05 and abs(means[g100][1] - means[g105][1]) <= 0.05
ruleP = gap185 and mid_ok185

print()
print(f"Rule K(r): mid-check {ruleK_mid} (1.00 vs midpoint {mid25:.4f}); gap>=0.15 {ruleK_gap} "
      f"(gap {means[g105][0] - means[g95][0]:.4f}) -> {ruleK}")
print(f"Rule p   : gap185 {gap185} (gap {means[g105][1] - means[g95][1]:.4f}); 1.00 mid {mid_ok185} -> {ruleP}")
if ruleK and not ruleP:
    verdict = "K depends on r (constant-K contradicted at edges)"
elif ruleP and not ruleK:
    verdict = "single K with wrong exponent consistent"
else:
    verdict = "INCONCLUSIVE (both or neither rule)"
print("VERDICT:", verdict)
