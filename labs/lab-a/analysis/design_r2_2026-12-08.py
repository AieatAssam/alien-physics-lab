"""Design two exact-circular A-B orbits (separations 6 and 8) for T=30 under the P-0044 law.

Circular relative speed: v_rel = sqrt(r * a_rel), a_rel = |F| (1/m_A + 1/m_B),
F = q_A q_B K(r) / r^2.5 (attractive). Centre of mass at (5,5), at rest.
Momentum zero: v_B = m_A v_rel / M, v_A = v_B - v_rel. Matches 2026-12-08 r1 001 layout.
Writes out/requests/2026-12-08/r2/lab-a/001.json and 002.json (research account, cost 2.2 each).
Run: python3 -I out/labs/lab-a/analysis/design_r2_2026-12-08.py
"""
import json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
Q = {"A": 1.0, "B": 0.5}; M = {"A": 1.0, "B": 0.72}
R_TAB = (5.0, 6.0, 7.0, 8.0, 9.0)
K_TAB = (17.834, 16.617, 15.121, 13.432, 11.624)

def K(r):
    for i in range(len(R_TAB) - 1):
        if R_TAB[i] <= r <= R_TAB[i + 1]:
            t = (r - R_TAB[i]) / (R_TAB[i + 1] - R_TAB[i])
            return K_TAB[i] + t * (K_TAB[i + 1] - K_TAB[i])
    raise ValueError(r)

def circular_setup(r, T=30.0, dt=0.05):
    F = Q["A"] * Q["B"] * K(r) / r ** 2.5
    a_rel = F * (1 / M["A"] + 1 / M["B"])
    vrel = math.sqrt(r * a_rel)
    mA, mB = M["A"], M["B"]; Mt = mA + mB
    vB = mA * vrel / Mt; vA = vB - vrel
    xA = 5.0 - (mB / Mt) * r; xB = 5.0 + (mA / Mt) * r
    return {"particles": [
                {"species": "A", "pos": [round(xA, 6), 5.0], "vel": [0.0, round(vA, 6)]},
                {"species": "B", "pos": [round(xB, 6), 5.0], "vel": [0.0, round(vB, 6)]}],
            "duration": T, "sample_dt": dt}, vrel

PURPOSE = {
 6.0: "Round 2 (2026-12-08) lab-a, CIRC_AB_r6_T30: exact model-circular A-B orbit at separation 6 (v_rel 1.1621, from the P-0044 law with K(6) node). Tracker, 30 units. Tests whether the long-time drift seen in r1 001 (RMSE/L 0.0126, eccentric by 1.2 percent) is general or orbit-specific. Pass: RMSE/L <= 0.010.",
 8.0: "Round 2 (2026-12-08) lab-a, CIRC_AB_r8_T30: exact model-circular A-B orbit at separation 8 (v_rel from the P-0044 law, K(8) node). Tracker, 30 units. Probes the upper K table (8-9), where the r1 001 model apocentre (9.09) overshot the measurement (8.64). Pass: RMSE/L <= 0.010.",
}
for idx, r in enumerate((6.0, 8.0), start=1):
    setup, vrel = circular_setup(r)
    req = {"request_id": f"2026-12-08/r2/lab-a/{idx:03d}", "lab": "lab-a", "account": "research",
           "purpose": PURPOSE[r], "setup": setup, "instruments": ["tracker"]}
    path = os.path.join(ROOT, f"out/requests/2026-12-08/r2/lab-a/{idx:03d}.json")
    with open(path, "w") as f:
        json.dump(req, f, indent=2); f.write("\n")
    cost = 1 + 0.02 * 2 * 30.0
    print(f"{idx:03d} r={r} v_rel={vrel:.4f} cost={cost:.2f} -> {path}")
    print(json.dumps(setup["particles"]))
