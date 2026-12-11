"""Write round-2 research requests 2026-12-11 r2 lab-a 001-008 (B-B edges and pericentre bracket, 2 repeats each).
Cost 2.2 each, 17.6 total of the 18 research credits left today. Run: python3 -I make_requests_r2_2026-12-11.py"""
import json, math, os
OUT = "/home/runner/work/alien-physics-lab/alien-physics-lab/out/requests/2026-12-11/r2/lab-a"
os.makedirs(OUT, exist_ok=True)
K = {7.0: 15.121, 9.0: 11.624}
def circ(r0):
    k = {7.0: 15.121, 9.0: 11.624}[r0]
    return math.sqrt(0.25 * k / (1.44 * r0 ** 1.5))
def pair(r0, u):
    return [{"species": "B", "pos": [round(5.0 - r0 / 2, 6), 5.0], "vel": [0.0, round(-u, 6)]},
            {"species": "B", "pos": [round(5.0 + r0 / 2, 6), 5.0], "vel": [0.0, round(u, 6)]}]
CONFIGS = [
    ("EDGE_HI_r9_circ_T30", "Upper edge of P-0046 (r0 = 9) with motion: circular B-B pair, K(9)=11.624, per-particle speed 0.2734, T 30. Law predicts separation 9.0 throughout; tests whether the B-B law holds at the stated upper initial separation once particles move.", pair(9.0, circ(9.0))),
    ("EDGE_LO_r7_0.9circ_T30", "Lower edge of P-0046 (r0 = 7) with motion: B-B pair at 0.9 x circular speed (0.3388), T 30. Law predicts pericentre 2.28 and apocentre 7.0; tests the lower initial separation under an eccentric orbit.", pair(7.0, 0.9 * circ(7.0))),
    ("BRACKET_pericentre_1.7", "Pericentre bracket between round-1 003-010 (law pericentre 2.0 passes, 1.5 fails at RMSE/L 0.076): B-B at r0 8, speed 0.2804, so the law's minimum separation is 1.70. T 30.", pair(8.0, 0.2804)),
    ("BRACKET_pericentre_1.8", "Pericentre bracket: B-B at r0 8, speed 0.2838, law minimum separation 1.80. Together with the 1.7 run it locates where the pair law's error rises above 0.01 between 1.5 and 1.9. T 30.", pair(8.0, 0.2838)),
]
n = 0
for label, purpose, parts in CONFIGS:
    for rep in (1, 2):
        n += 1
        rid = f"2026-12-11/r2/lab-a/{n:03d}"
        req = {"request_id": rid, "lab": "lab-a", "account": "research",
               "purpose": f"{label} rep{rep}: {purpose}",
               "setup": {"particles": parts, "duration": 30.0, "sample_dt": 0.05},
               "instruments": ["tracker"]}
        assert len(req["purpose"]) <= 500
        with open(os.path.join(OUT, f"{n:03d}.json"), "w") as f:
            json.dump(req, f, indent=2); f.write("\n")
print("wrote", n, "requests")
