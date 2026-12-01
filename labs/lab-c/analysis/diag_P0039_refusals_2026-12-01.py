"""Diagnostic (not judged): P-0039 model dynamics for in-domain lab-c runs that predict() refuses.
Two variants: (a) R_HI widened to 7.5 (domain-edge mismatch), (b) contact check disabled (predicted pair <= 2.5).
Reports RMSE/L against measured positions and measured / predicted min separation.
"""
import importlib.util, json, math, os

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
L = 10.0
spec = importlib.util.spec_from_file_location("p0039", os.path.join(REPO, "papers/P-0039/model.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

def run_model(setup, r_hi=None, contact=True):
    m.R_HI = 7.5 if r_hi else 7.1
    parts = setup["particles"]
    species = [p["species"] for p in parts]
    x = [list(map(float, p["pos"])) for p in parts]
    v = [[0.0, 0.0] for _ in x]
    dur = float(setup["duration"]); dt = float(setup["sample_dt"])
    n_samp = int(round(dur / dt)); n_sub = max(1, int(math.ceil(dt / m.H_MAX - 1e-9))); h = dt / n_sub
    out = [(0.0, [list(p) for p in x], math.dist(x[0], x[1]))]
    mind = math.dist(x[0], x[1])
    for s in range(1, n_samp + 1):
        for _ in range(n_sub):
            x, v = m._step(x, v, species, h)
            mind = min(mind, math.dist(x[0], x[1]))
        out.append((round(s * dt, 9), [list(p) for p in x], math.dist(x[0], x[1])))
    return out, mind

REQS = [
 "2026-11-23/r2/lab-c/009", "2026-11-23/r2/lab-c/010",
 "2026-11-24/r1/lab-c/009", "2026-11-24/r1/lab-c/010",
 "2026-11-24/r3/lab-c/001", "2026-11-24/r3/lab-c/003", "2026-11-24/r3/lab-c/008",
]
for rid in REQS:
    req = json.load(open(os.path.join(REPO, "requests", rid + ".json")))
    res = json.load(open(os.path.join(REPO, "results", rid + ".json")))
    setup = req["setup"]
    r0 = math.dist(setup["particles"][0]["pos"], setup["particles"][1]["pos"])
    species = "".join(p["species"] for p in setup["particles"])
    traj, pmind = run_model(setup, r_hi=True, contact=False)
    pm = {round(t, 6): pos for t, pos, _ in traj}
    se, cnt, mmind = 0.0, 0, 1e9
    maxsep_meas = 0.0
    for s in res["samples"]:
        t = round(s["t"], 6)
        d = math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"])
        mmind = min(mmind, d); maxsep_meas = max(maxsep_meas, d)
        if t not in pm:
            continue
        for a, b in zip(s["particles"], pm[t]):
            dx = a["pos"][0] - b[0]; dy = a["pos"][1] - b[1]
            se += dx * dx + dy * dy; cnt += 1
    rmse = math.sqrt(se / (2 * cnt))
    print(rid, species, "r0=%.2f T=%g" % (r0, setup["duration"]),
          "RMSE/L(widened, no contact refusal)=%.5f" % (rmse / L),
          "measured minsep=%.2f maxsep=%.2f" % (mmind, maxsep_meas),
          "predicted minsep=%.2f" % pmind)
