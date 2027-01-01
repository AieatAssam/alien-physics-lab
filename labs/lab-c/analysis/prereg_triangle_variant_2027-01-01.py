"""Pre-registered law C pair-sum prediction for an A-C-C triangle variant (one C at a larger radius).

Setup (fixed before filing): centre (5, 5). A at angle 90 deg, radius R = 2.5/sqrt(3).
C1 at angle 210 deg, radius R. C2 at angle -30 deg, radius 1.3 R (moved outward).
All three speed 0.3 tangential, CCW. Species A, C, C. T 2.0, sample_dt 0.01.
Law: standing law C pair-sum, s(r) K(r)/r^2.5, floor 0.5, no three-body term, RK4 step 0.001, walls 0 and 10.
Scored window t <= 1.5 (pre-contact). Falsifiers, same as 2026-12-31 triangle:
  RMSE/L (t <= 1.5) > 0.1, or any particle > 0.5 from predicted at t = 1.5.
Usage: python3 -I prereg_triangle_variant_2027-01-01.py <repo_root> <out_json>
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
radii = [R, R, 1.3 * R]
angs = [math.pi / 2, 7 * math.pi / 6, -math.pi / 6]
sp = ["A", "C", "C"]
pos0 = [[c[0] + r * math.cos(a), c[1] + r * math.sin(a)] for r, a in zip(radii, angs)]
vel0 = []
for p in pos0:
    rx, ry = p[0] - c[0], p[1] - c[1]
    d = math.hypot(rx, ry)
    vel0.append([-ry / d * 0.3, rx / d * 0.3])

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
    "status": "pre-registered before filing (2027-01-01 r3)",
    "request_id": "2027-01-01/r3/lab-c/001",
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
print("vel0", [[round(x, 4) for x in v] for v in vel0])
print("min sep", out["min_sep"])
print("predicted t=1.5", [[round(x, 3) for x in p] for p in samples[150]["pos"]])
