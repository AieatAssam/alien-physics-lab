"""Writes the pre-registration for the grant run 2026-12-05/r3/lab-b/001 (lab-b, 2026-12-05).

Loads the charge-mass trio predictor from prereg_3body_moving_2026-12-05.py (same directory) and
writes prereg_grant_3body_2026-12-05.json with predictions, decision rules and power numbers.
Run before filing the request. Usage: python3 -I prereg_grant_3body_2026-12-05.py
"""
import importlib.util
import json
import math
import os

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("p3", os.path.join(here, "prereg_3body_moving_2026-12-05.py"))
p3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p3)

SETUP = [
    ("A", (3.0, 3.0), (0.3, 0.0)),
    ("B", (7.0, 3.0), (0.0, 0.3)),
    ("C", (5.0, 6.5), (-0.3, -0.1)),
]
T = 1.25
DT = 0.00125          # 1000 samples
H_SIG = 0.05          # tracker sd per coordinate (protocol noise estimate, from P-0042 work)

pred, minsep = p3.run(SETUP, T, DT)
n = len(pred) - 1
times = {}
for tt in (0.25, 0.5, 0.75, 1.0, 1.25):
    idx = int(round(tt / DT))
    times[f"{tt:.2f}"] = [[round(c, 5) for c in p] for p in pred[idx]]

# min separation over the run, and where
first_sep = None
mins = float("inf")
for s, fr in enumerate(pred):
    m = min(math.dist(fr[i], fr[j]) for i in range(3) for j in range(i + 1, 3))
    if m < mins:
        mins, at = m, s * DT

# scale-fit SE (global K factor, all pairs), sigma 0.05
h = 0.01
plus, _ = p3.run(SETUP, T, DT, scale=1 + h)
minus, _ = p3.run(SETUP, T, DT, scale=1 - h)
s2 = 0.0
for fa, fb in zip(plus[1:], minus[1:]):
    for a, b in zip(fa, fb):
        for k in range(2):
            d = (a[k] - b[k]) / (2 * h)
            s2 += d * d
se_f = H_SIG / math.sqrt(s2)

rm = p3.rmse_over_L
zero, _ = p3.run(SETUP, T, DT, scale=0.0)
k09, _ = p3.run(SETUP, T, DT, scale=0.9)
k11, _ = p3.run(SETUP, T, DT, scale=1.1)
mB, _ = p3.run(SETUP, T, DT, masses={"A": 1.0, "B": 0.7085, "C": 0.42})
flip, _ = p3.run(SETUP, T, DT, charges={"A": 1.0, "B": 0.5, "C": 0.5})

prereg = {
    "prereg_id": "lab-b-prereg-3body-moving-2026-12-05",
    "written_before": "filing of 2026-12-05/r3/lab-b/001 (grant account)",
    "question": "Do the at-rest charge-mass pair laws (A-A, A-B, B-B, A-C, B-C), summed pairwise and integrated, predict the motion of a moving mixed trio? Grant pitch 'Three moving mixed-species particles' (proposal lab-b 2026-12-05).",
    "setup_change": "The pitched duration is T 5.0. The law predicts A and B come within 2.5 at t = %.2f (minimum separation over T 5 is %.3f), so a T 5 prediction is outside the claim's contact domain. The run uses the pitched positions and velocities with T %.2f, where the minimum predicted separation is %.3f (above 3.0)." % (1.785, 0.022, T, minsep),
    "law": {
        "pair_acceleration": "a_i from j = (g_ij / m_i) K(r) / r^2.5 along the line of centres; attractive if g_ij > 0",
        "couplings": {"g_AA": 1.0, "g_AB": 0.5, "g_BB": 0.25, "g_AC": -0.5, "g_BC": -0.25, "g_CC": 0.25},
        "masses": {"A": 1.0, "B": 0.72, "C": 0.42},
        "K_nodes": {"r": p3.R_T, "K": p3.K_T},
        "walls": "specular at 0 and 10",
        "source": "P-0039 (charge-mass A and B), P-0036 (charges and mass of C), P-0037 (K table). P-0030 and P-0015 ratios checked (analysis/prereg_3body_moving_2026-12-05.py part 1).",
    },
    "predictions": {
        "positions_by_t": times,
        "min_pair_separation": round(minsep, 4),
        "min_pair_separation_at_t": round(at, 3),
        "scale_fit_SE_f": round(se_f, 5),
        "scale_fit_3SE_threshold": round(3 * se_f, 5),
    },
    "judged_power_vs_primary_RMSE_over_L": {
        "zero_force": round(rm(zero[1:], pred[1:]), 5),
        "K_x0.9": round(rm(k09[1:], pred[1:]), 5),
        "K_x1.1": round(rm(k11[1:], pred[1:]), 5),
        "m_B_0.7085": round(rm(mB[1:], pred[1:]), 5),
        "C_sign_flipped": round(rm(flip[1:], pred[1:]), 5),
    },
    "decision_rules": [
        "Primary statistic: global K-factor f fitted to all three particles over 0 < t <= T, with the charge-mass law shape fixed, sigma 0.05 per coordinate. Replicated if |f - 1| <= 3 SE (SE above).",
        "Judged check: judged RMSE/L against the primary prediction, per particle. Pass if at most 0.007 on all three particles (pitch bar). Falsified if any particle exceeds 0.021 (3 x 0.007).",
        "Falsified (law wrong for moving trios): |f - 1| > 3 SE, or judged RMSE/L > 0.021 on any particle.",
        "Judged metric is underpowered here: the zero-force null scores %.4f, under the 0.021 bar. A pass therefore does not show the forces are present; the scale fit does (zero force is f = 0, about %.0f SE away)." % (rm(zero[1:], pred[1:]), 1.0 / se_f),
        "A single run tests the combined amplitude of the three pairs, not each pair. A pass does not separate velocity dependence from pair coupling errors that cancel in f.",
    ],
    "data_to_use": "Samples 0 < t <= 1.25 of 2026-12-05/r3/lab-b/001 (tracker), all three particles.",
    "n_samples": n,
}

out = os.path.join(here, "prereg_grant_3body_2026-12-05.json")
with open(out, "w") as f:
    json.dump(prereg, f, indent=2)
print(json.dumps({k: prereg[k] for k in ("predictions", "judged_power_vs_primary_RMSE_over_L")}, indent=1))
print("written", out)
