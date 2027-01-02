"""Pre-registered law C pair-sum prediction: A-C-C triangle (side 2.5, same geometry as 2026-12-31/r2/lab-c/001) AT REST.
Purpose: does the three-body deviation depend on motion? Compare with the moving triangle (speed 0.3 CCW).
Setup (fixed before filing): centre (5,5), radius R = 2.5/sqrt(3), A at 90 deg, C1 at 210 deg, C2 at -30 deg, all velocities 0.
Species A, C, C. T 2.0, sample_dt 0.01. Law: standing law C pair-sum, s(r) K(r)/r^2.5, floor 0.5, no three-body term,
RK4 step 0.001, walls 0 and 10. Scored window t <= 1.5. Falsifiers: RMSE/L (t <= 1.5) > 0.1, or any particle > 0.5 from predicted at t = 1.5.
Usage: python3 -I prereg_triangle_rest_2027-01-02.py <repo_root> <out_json>
"""
import json, math, os, sys

root, out_path = sys.argv[1], sys.argv[2]
src = open(os.path.join(root, "labs/lab-c/analysis/nbody_pairlaw_stdlib.py")).read().replace("\nmain()\n", "\n")
ns = {}
exec(compile(src, "nb", "exec"), ns)
K0 = ns["K"]
ns["K"] = lambda r: min(1.0, 0.39 + 0.30 * r) * K0(r)
step, L = ns["step"], ns["L"]

R = 2.5 / math.sqrt(3.0)
c = (5.0, 5.0)
angs = [math.pi / 2, 7 * math.pi / 6, -math.pi / 6]
sp = ["A", "C", "C"]
pos0 = [[c[0] + R * math.cos(a), c[1] + R * math.sin(a)] for a in angs]
vel0 = [[0.0, 0.0] for _ in angs]

DUR, DT, H = 2.0, 0.01, 0.001
pos = [list(p) for p in pos0]
vel = [list(v) for v in vel0]
t = 0.0
samples = [{"t": 0.0, "pos": [list(p) for p in pos]}]
min_sep = {"AC": math.inf, "CC": math.inf}
for i in range(1, int(round(DUR / DT)) + 1):
    tg = i * DT
    while t < tg - 1e-12:
        hh = min(H, tg - t)
        pos, vel = step(pos, vel, hh, sp)
        t += hh
    samples.append({"t": round(tg, 9), "pos": [list(p) for p in pos]})
    for a, b, key in ((0, 1, "AC"), (0, 2, "AC"), (1, 2, "CC")):
        d = math.dist(pos[a], pos[b])
        if d < min_sep[key]:
            min_sep[key] = d
out = {
    "status": "pre-registered before filing (2027-01-02 r1)",
    "request_id": "2027-01-02/r1/lab-c/001",
    "law": "standing law C, pair-summed, no three-body term",
    "setup": {"species": sp, "pos0": pos0, "vel0": vel0, "duration": DUR, "sample_dt": DT},
    "min_sep": {k: round(v, 4) for k, v in min_sep.items()},
    "falsifiers": ["RMSE/L (t <= 1.5) > 0.1", "any particle > 0.5 from predicted at t = 1.5"],
    "scored_window_t_max": 1.5,
    "L": L,
    "samples": [{"t": s["t"], "pos": [[round(x, 6) for x in p] for p in s["pos"]]} for s in samples],
}
with open(out_path, "w") as f:
    json.dump(out, f)
print("pos0", [[round(x, 4) for x in p] for p in pos0])
print("min sep", out["min_sep"])
print("predicted t=1.5", [[round(x, 3) for x in p] for p in samples[150]["pos"]])
print("predicted t=2.0", [[round(x, 3) for x in p] for p in samples[-1]["pos"]])
