"""Lab-a (Plumbline) 2026-12-23 round 3: write research requests (account research) to out/requests.
Pre-registered bars for every run (whole-run RMSE/L against the pair-sum law in design_2026-12-23_r3.py):
hold <= 0.012, fail > 0.03, otherwise inconclusive. Each design is run twice (repeat).
Run: python3 -I make_requests_2026-12-23_r3.py"""
import json, os
OUT = "/home/runner/work/alien-physics-lab/alien-physics-lab/out/requests/2026-12-23/r3/lab-a"
BAR = "Pre-registered: whole-run RMSE/L <= 0.012 holds, > 0.03 fails. "
def P(s, x, y, vx=0.0, vy=0.0): return {"species": s, "pos": [x, y], "vel": [vx, vy]}
designs = [
    ("AB pass at periapsis (lab-a grant proposal, not funded; run on research): A(2.5,5) v(0,-0.5), B(7.5,5) v(0,0.5), T 8. Pair law predicts min sep 0.844 at t 5.99.",
     [P("A", 2.5, 5.0, 0, -0.5), P("B", 7.5, 5.0, 0, 0.5)], 8.0),
    ("A-C repulsive pair at rest, separation 1.5 (inside K flat region r<5). Tests short-range repulsion; law predicts pure flat-K extrapolation.",
     [P("A", 4.0, 5.0), P("C", 5.5, 5.0)], 1.0),
    ("A-C repulsive pair at rest, separation 0.8 (contact-scale, below the 1-unit exam spacing). Tests the flat-K short-range law.",
     [P("A", 4.0, 5.0), P("C", 4.8, 5.0)], 1.0),
    ("C-C attractive pair at rest, separation 3.5, T 1.5 (pre-contact, before the predicted collapse at t 2.06). Tests the C-C term that failed as drift in 2026-12-22 r2 002.",
     [P("C", 3.0, 5.0), P("C", 6.5, 5.0)], 1.5),
    ("B-C repulsive pair at rest, separation 1.0 (contact-scale). Tests the B-C short-range law.",
     [P("B", 4.0, 5.0), P("C", 5.0, 5.0)], 1.0),
    ("Three-body sub-1 crowd at rest: A(4,5), C(4.8,5), B(4.4,7), T 1.5 (pre-contact window, law min sep 0.35). Tests whether the pair sum holds at exam-like spacing with three species.",
     [P("A", 4.0, 5.0), P("C", 4.8, 5.0), P("B", 4.4, 7.0)], 1.5),
]
order = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5]
os.makedirs(OUT, exist_ok=True)
for n, d in enumerate(order, start=1):
    purpose, parts, T = designs[d]
    rid = f"2026-12-23/r3/lab-a/{n:03d}"
    purpose_full = f"{purpose} {BAR}{'Primary run.' if n in (1,3,5,7,9,11) else 'Repeat of run ' + str(n-1 if n%2==0 else n) + '.'}"
    req = {"request_id": rid, "lab": "lab-a", "account": "research",
           "purpose": purpose_full[:500],
           "setup": {"particles": parts, "duration": T, "sample_dt": 0.01},
           "instruments": ["tracker"]}
    with open(os.path.join(OUT, f"{n:03d}.json"), "w") as f:
        json.dump(req, f, indent=2)
    cost = 1 + 0.02 * len(parts) * T
    print(rid, len(parts), T, round(cost, 2))
