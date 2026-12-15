"""Lab-a round 2 (2026-12-15) design. Screens three mirrored two-particle pairs with the N-body
K-table integrator (triple_additivity_2026-12-13.py) BEFORE filing, then writes requests.
Pre-registered reading (set before data): RMSE/L <= 0.02 at T30 in both repeats = the pair law holds
moving at that species pair and separation; both > 0.03 = fails there.
Designs (mirrored about (5,5), tangential velocities along y; speeds are circular for each pair, see scan_v_round2b):
  C-C r0 8.0, circular speed 0.4203 (mirrored)
  B-B r0 6.0, circular speed 0.443
  C-C r0 6.0, circular speed 0.5801
Why: any species-list claim with [A,C] or [B,C] also admits A-A, B-B and C-C pairs (judge rule),
so each same-species law must be known before a mixed claim is filed.
Run: python3 -I design_round2_2026-12-15.py"""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", os.path.join(ROOT, "labs/lab-a/analysis/triple_additivity_2026-12-13.py"))
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)

def pair_req(sp, r0, v, idx):
    xa, xb = 5 - r0 / 2, 5 + r0 / 2
    return {"request_id": f"2026-12-15/r2/lab-a/{idx:03d}", "lab": "lab-a", "account": "research",
            "purpose": f"{sp[0]}-{sp[1]} pair, moving, r0 {r0}, tangential +/-{v} (circular), T30. "
                       "Pre-reg: RMSE/L <= 0.02 at T30 both repeats = pair law holds moving here; both > 0.03 = fails.",
            "setup": {"particles": [
                {"species": sp[0], "pos": [xa, 5.0], "vel": [0.0, v]},
                {"species": sp[1], "pos": [xb, 5.0], "vel": [0.0, -v]}],
                "duration": 30.0, "sample_dt": 0.05},
            "instruments": ["tracker"]}

designs = [("C", "C", 8.0, 0.4203, 5), ("B", "B", 6.0, 0.443, 7), ("C", "C", 6.0, 0.5801, 9)]
reqs = []
for sp0, sp1, r0, v, base in designs:
    for rep in (0, 1):
        reqs.append(pair_req((sp0, sp1), r0, v, base + rep))

for q in reqs:
    law = ta.run(q)
    seps = [math.dist(p[0], p[1]) for p in law.values()]
    inside = all(0 <= c <= 10 for p in law.values() for xy in p for c in xy)
    print(q["request_id"], q["purpose"][:24], f"sep min {min(seps):.3f} max {max(seps):.3f} inside {inside}")

if __name__ == "__main__":
    out_dir = os.path.join(ROOT, "out/requests/2026-12-15/r2/lab-a")
    os.makedirs(out_dir, exist_ok=True)
    for q in reqs:
        path = os.path.join(out_dir, q["request_id"].split("/")[-1] + ".json")
        with open(path, "w") as f:
            json.dump(q, f, indent=2); f.write("\n")
        print("wrote", path)
