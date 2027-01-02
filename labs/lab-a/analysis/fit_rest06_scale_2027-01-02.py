"""Round 3 (2027-01-02): fit a scale s on the P-0059 pair force at r=0.6 for each at-rest pair run (r2 001-009).
Model: P-0059 two-body integration with force multiplied by s (same r-dependence). Grid search on s, t<=2 RMSE
over both particles. Pure python, run with python3 -I. Reads results and the P-0059 model from the repo."""
import json, math, sys, importlib.util
REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("m", f"{REPO}/papers/P-0059/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

def run_scaled(setup, s, tmax=2.0):
    parts = setup["particles"]; sp = [p["species"] for p in parts]
    pos = [list(map(float, p["pos"])) for p in parts]; vel = [list(map(float, p["vel"])) for p in parts]
    orig = m._accel
    def acc(p, spc):
        a = orig(p, spc); return [[s * x for x in ai] for ai in a]
    m._accel = acc
    out = {0.0: [list(x) for x in pos]}
    t = 0.0; h = m.H
    try:
        for i in range(1, int(round(tmax / 0.01)) + 1):
            target = round(i * 0.01, 9)
            while t < target - 1e-12:
                hh = min(h, target - t); pos, vel = m._step(pos, vel, sp, hh); t += hh
            out[target] = [list(x) for x in pos]
    finally:
        m._accel = orig
    return out

def score(rid, s):
    rq = json.load(open(f"{REPO}/requests/{rid}.json")); rs = json.load(open(f"{REPO}/results/{rid}.json"))
    pred = run_scaled(rq["setup"], s)
    e2 = 0.0; n = 0
    for smp in rs["samples"]:
        t = round(smp["t"], 9)
        if t not in pred or t > 2.0 + 1e-9: continue
        for q in smp["particles"]:
            pp = pred[t][q["id"]]
            e2 += sum((pp[k] - q["pos"][k]) ** 2 for k in range(2)); n += 2
    return math.sqrt(e2 / n) / 10

if __name__ == "__main__":
    for rid in sys.argv[1:]:
        best = None
        grid = [0.5 + 0.05 * i for i in range(0, 31)]  # 0.5 .. 2.0
        res = [(score(rid, s), s) for s in grid]
        best = min(res)
        base = score(rid, 1.0)
        print(f"{rid} base(s=1) RMSE/L={base:.4f}  best s={best[1]:.2f} RMSE/L={best[0]:.4f}")
