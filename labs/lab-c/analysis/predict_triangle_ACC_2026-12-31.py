"""Pre-registered law C pair-sum prediction for the A-C-C non-contact triangle (2026-12-31 grant run).

Setup (fixed before any result): equilateral triangle, side 2.5, centred (5, 5), circumradius 2.5/sqrt(3).
A at top, C1 lower-left, C2 lower-right. Each particle has speed 0.3 tangential, counter-clockwise.
Law: standing law C (P-0036 K nodes, bounded scale s(r) = min(1, 0.39 + 0.30 r), r floored at 0.5),
pair-summed, no three-body term, RK4 step 0.001, specular walls at 0 and 10. Duration 5.0, sample_dt 0.01.

REVISED before filing the request (2026-12-31): the original design ("no pair reaches contact by t 5")
is false under law C. The C-C pair (q*q = +0.25) attracts and reaches contact (~0.11) at t ~1.8 for every
side 2.5 to 4.0 (scan_triangle_sides_2026-12-31.py). So the scored window is pre-contact only, t <= 1.5.
Revised falsifiers:
  - RMSE/L (samples t <= 1.5) > 0.1, or
  - any particle more than 0.5 from its predicted position at t = 1.5.
Post-contact samples (t > 1.8) are logged as data only and are not scored (notebook: post-contact is not reproducible).

Usage: python3 -I predict_triangle_ACC_2026-12-31.py <repo_root> <out_json>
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
angles = {"A": math.pi / 2, "C": None}
pos0 = [
    [c[0] + R * math.cos(math.pi / 2), c[1] + R * math.sin(math.pi / 2)],          # A (top)
    [c[0] + R * math.cos(7 * math.pi / 6), c[1] + R * math.sin(7 * math.pi / 6)],  # C1 (lower-left)
    [c[0] + R * math.cos(-math.pi / 6), c[1] + R * math.sin(-math.pi / 6)],        # C2 (lower-right)
]
sp = ["A", "C", "C"]
vel0 = []
for p in pos0:
    rx, ry = p[0] - c[0], p[1] - c[1]
    d = math.hypot(rx, ry)
    vel0.append([-ry / d * 0.3, rx / d * 0.3])  # CCW tangent, speed 0.3

DUR, DT, H = 5.0, 0.01, 0.001
pos = [list(p) for p in pos0]
vel = [list(v) for v in vel0]
t = 0.0
samples = [{"t": 0.0, "pos": [list(p) for p in pos]}]
min_sep = (math.dist(pos[0], pos[1]), 0.0)
min_cc = (math.dist(pos[1], pos[2]), 0.0)
for i in range(1, int(round(DUR / DT)) + 1):
    tg = i * DT
    while t < tg - 1e-12:
        hh = min(H, tg - t)
        pos, vel = step(pos, vel, hh, sp)
        t += hh
    samples.append({"t": round(tg, 9), "pos": [list(p) for p in pos]})
    for a, b in ((0, 1), (0, 2), (1, 2)):
        d = math.dist(pos[a], pos[b])
        if d < min_sep[0] and (a, b) != (1, 2):
            min_sep = (d, tg)
        if (a, b) == (1, 2) and d < min_cc[0]:
            min_cc = (d, tg)

out = {
    "status": "pre-registered (revised before filing; scored window t <= 1.5)",
    "request_id": "2026-12-31/r2/lab-c/001",
    "law": "standing law C, pair-summed, s(r)*K(r)/r^2.5, floor 0.5, no three-body term",
    "setup": {"species": sp, "pos0": pos0, "vel0": vel0, "duration": DUR, "sample_dt": DT},
    "min_AC_sep": {"value": round(min_sep[0], 4), "t": round(min_sep[1], 3)},
    "min_CC_sep": {"value": round(min_cc[0], 4), "t": round(min_cc[1], 3)},
    "predicted_t5": [[round(x, 5) for x in p] for p in samples[-1]["pos"]],
    "samples": [{"t": s["t"], "pos": [[round(x, 6) for x in p] for p in s["pos"]]} for s in samples],
    "falsifiers": ["RMSE/L (t <= 1.5) > 0.1", "any particle > 0.5 from predicted at t = 1.5"],
    "scored_window_t_max": 1.5,
    "L": L,
}
with open(out_path, "w") as f:
    json.dump(out, f)
print("pos0", [[round(x, 4) for x in p] for p in pos0])
print("vel0", [[round(x, 4) for x in v] for v in vel0])
print("min A-C sep", out["min_AC_sep"], " min C-C sep", out["min_CC_sep"])
print("predicted t=5 positions", out["predicted_t5"])
