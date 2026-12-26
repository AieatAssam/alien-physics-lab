# (1) Galilean test on round-2 pairs: relative separation vector of 016 vs 005, 017 vs 001, 018 vs 012 (measured).
# (2) P-0055 pair-sum law with its domain guard bypassed, scored on round-2 runs 001-020 (2-D RMSE/L).
# (3) Clean check + errors for in-domain runs of mine that could replicate P-0055 c1 (moving, T>=10).
import sys, os, math, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score_lib as sl
R2 = "2026-12-26/r2/lab-b/%03d"
def rel_traj(rid):
    res = sl.load_result(rid)
    out = []
    for smp in res["samples"]:
        P = {p["id"]: p["pos"] for p in smp["particles"]}
        out.append((smp["t"], P[1][0] - P[0][0], P[1][1] - P[0][1]))
    return out
def rel_rms(a, b):
    se, n = 0.0, 0
    for (t1, x1, y1), (t2, x2, y2) in zip(a, b):
        if t1 > 2.0 + 1e-9: break
        se += (x1 - x2) ** 2 + (y1 - y2) ** 2; n += 1
    return math.sqrt(se / n) / 10.0
print("(1) Galilean: relative-vector RMS difference, t<=2, over L")
for moved, rest in [(16, 5), (17, 1), (18, 12), (15, 5)]:
    print("   %03d vs %03d : %.4f" % (moved, rest, rel_rms(rel_traj(R2 % moved), rel_traj(R2 % rest))))
# (2) P-0055 law with domain guard removed. Use its module internals directly.
M55 = sl.ROOT + "/papers/P-0055/model.py"
mod = sl.load_model(M55)
def predict_unguarded(setup):
    parts = setup["particles"]
    sp = [p["species"] for p in parts]
    pos = [[float(p["pos"][0]), float(p["pos"][1])] for p in parts]
    vel = [[float(p["vel"][0]), float(p["vel"][1])] for p in parts]
    dur, dt = float(setup["duration"]), float(setup["sample_dt"])
    n_samp = int(round(dur / dt)); t = 0.0; samples = []
    for i in range(n_samp + 1):
        target = round(i * dt, 9)
        while t < target - 1e-12:
            h = min(mod.H, target - t)
            pos, vel = mod._step(pos, vel, sp, h); t += h
        t = target
        samples.append({"t": target, "particles": [{"id": k, "species": sp[k], "pos": list(pos[k])} for k in range(len(pos))]})
    return samples
print("(2) P-0055 law, guard removed, round-2 runs (2-D RMSE/L; full run)")
for k in range(1, 21):
    rid = R2 % k
    req = sl.load_request(rid); res = sl.load_result(rid)
    pred = predict_unguarded(req["setup"])
    se, n = 0.0, 0
    for smp, psmp in zip(res["samples"], pred):
        pm = {q["id"]: q["pos"] for q in psmp["particles"]}
        for obs in smp["particles"]:
            dx = pm[obs["id"]][0] - obs["pos"][0]; dy = pm[obs["id"]][1] - obs["pos"][1]
            se += dx * dx + dy * dy; n += 1
    print("   %03d  %.4f" % (k, math.sqrt(se / n) / 10.0))
