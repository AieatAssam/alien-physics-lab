"""Writes lab-a round-2 research requests (2026-12-24) under out/requests. Run: python3 -I make_requests_2026-12-24_r2.py"""
import json, os
BASE = "/home/runner/work/alien-physics-lab/alien-physics-lab/out/requests/2026-12-24/r2/lab-a"
PRED = {"AB_pass": "law min sep 0.391 at t 4.85; bars hold <= 0.012, fail > 0.03",
        "AC05": "law min sep 0.50 (start), end sep 7.45; bars hold <= 0.012, fail > 0.03",
        "AC07": "law min sep 0.70 (start), end sep 8.00; bars hold <= 0.012, fail > 0.03",
        "BC05": "law min sep 0.50 (start), end sep 7.74; bars hold <= 0.012, fail > 0.03",
        "BC07": "law min sep 0.70 (start), end sep 5.94; bars hold <= 0.012, fail > 0.03"}
def pr(s, p, v): return {"species": s, "pos": p, "vel": v}
DES = [
 ("AB_pass", "A-B tangential pass, periapsis 0.39 (lab-a proposal design, research account). Law: " , [pr("A",[2.5,5.0],[0.0,-0.4]), pr("B",[7.5,5.0],[0.0,0.4])], 8.0, 0.01),
 ("AC05", "A-C repulsive at rest, sep 0.5 (sub-1 repulsive channel). Law: ", [pr("A",[4.0,5.0],[0,0]), pr("C",[4.5,5.0],[0,0])], 1.0, 0.01),
 ("AC07", "A-C repulsive at rest, sep 0.7 (sub-1 repulsive channel). Law: ", [pr("A",[4.0,5.0],[0,0]), pr("C",[4.7,5.0],[0,0])], 1.0, 0.01),
 ("BC05", "B-C repulsive at rest, sep 0.5 (sub-1 repulsive channel). Law: ", [pr("B",[4.0,5.0],[0,0]), pr("C",[4.5,5.0],[0,0])], 1.0, 0.01),
 ("BC07", "B-C repulsive at rest, sep 0.7 (sub-1 repulsive channel). Law: ", [pr("B",[4.0,5.0],[0,0]), pr("C",[4.7,5.0],[0,0])], 1.0, 0.01),
]
n = 0
for key, text, parts, T, dt in DES:
    for rep in (1, 2):
        n += 1
        req = {"request_id": f"2026-12-24/r2/lab-a/{n:03d}", "lab": "lab-a", "account": "research",
               "purpose": (text + PRED[key] + f". Repeat {rep} of 2. Pre-registered, RMSE/L over whole run.")[:500],
               "setup": {"particles": parts, "duration": T, "sample_dt": dt},
               "instruments": ["tracker"]}
        os.makedirs(BASE, exist_ok=True)
        json.dump(req, open(os.path.join(BASE, f"{n:03d}.json"), "w"), indent=2)
print("wrote", n)
