"""Pre-registered law C prediction for a sub-1 repulsive A-C pair (r0 = 0.8), moving sideways at 0.3.
Setup (fixed before filing, round 2 2027-01-02): A at (5.0, 5.0) vel (0, +0.3); C at (5.8, 5.0) vel (0, -0.3). T 2.0, sample_dt 0.01.
Law: standing law C pair force, s(r) K(r)/r^2.5 with s(r) = min(1, 0.39 + 0.30 r), RK4 step 0.001, specular walls.
Scored window t <= 2.0. Pass: RMSE/L (t <= 2) < 0.05. Failure: >= 0.05.
Usage: python3 -I prereg_subone_AC_2027-01-02.py <repo_root> <out_json>
"""
import json, math, os, sys
root, out_path = sys.argv[1], sys.argv[2]
src = open(os.path.join(root, "labs/lab-c/analysis/nbody_pairlaw_stdlib.py")).read().replace("\nmain()\n", "\n")
ns = {}
exec(compile(src, "nb", "exec"), ns)
K0 = ns["K"]
ns["K"] = lambda r: min(1.0, 0.39 + 0.30 * r) * K0(r)
step, L = ns["step"], ns["L"]
sp = ["A", "C"]
pos = [[5.0, 5.0], [5.8, 5.0]]
vel = [[0.0, 0.3], [0.0, -0.3]]
DUR, DT, H = 2.0, 0.01, 0.001
t = 0.0
samples = [{"t": 0.0, "pos": [list(p) for p in pos]}]
for i in range(1, int(round(DUR / DT)) + 1):
    tg = i * DT
    while t < tg - 1e-12:
        hh = min(H, tg - t)
        pos, vel = step(pos, vel, hh, sp)
        t += hh
    samples.append({"t": round(tg, 9), "pos": [list(p) for p in pos]})
out = {
    "status": "pre-registered before filing (2027-01-02 r2)",
    "request_id": "2027-01-02/r2/lab-c/001",
    "law": "standing law C pair force with s(r) scale (r < 1 extends the repulsive scale)",
    "setup": {"species": sp, "pos0": [[5.0, 5.0], [5.8, 5.0]], "vel0": [[0.0, 0.3], [0.0, -0.3]], "duration": DUR, "sample_dt": DT},
    "falsifier": "RMSE/L (t <= 2) >= 0.05",
    "scored_window_t_max": 2.0,
    "L": L,
    "samples": [{"t": s["t"], "pos": [[round(x, 6) for x in p] for p in s["pos"]]} for s in samples],
}
with open(out_path, "w") as f:
    json.dump(out, f)
print("predicted t=2", [[round(x, 4) for x in p] for p in samples[-1]["pos"]])
print("predicted min AC sep", round(min(math.dist(s["pos"][0], s["pos"][1]) for s in samples), 4))
