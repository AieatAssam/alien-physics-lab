"""Score P-0046 (papers/P-0046/model.py) on lab-vernier B-B runs.
Error = RMSE over coordinates, particles and samples, divided by L = 10.
In-domain test (claim P-0046-c1): species B only, <= 2 particles, every initial pair sep in [7.0, 9.0].
Run: python3 -I score_p0046_2026-12-10.py
"""
import importlib.util, json, math
import numpy as np

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p46", f"{ROOT}/papers/P-0046/model.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

RIDS = (["2026-11-30/r3/lab-vernier/002", "2026-11-30/r3/lab-vernier/007"]
        + [f"2026-12-10/r1/lab-vernier/{i:03d}" for i in range(11, 17)])
BAR = 3 * 0.007


def run(rid):
    rq = json.load(open(f"{ROOT}/requests/{rid}.json"))
    rs = json.load(open(f"{ROOT}/results/{rid}.json"))
    setup = rq["setup"]
    parts = setup["particles"]
    seps = [math.dist(a["pos"], b["pos"]) for i, a in enumerate(parts) for b in parts[i + 1:]]
    dom = (all(7.0 - 1e-9 <= s <= 9.0 + 1e-9 for s in seps)
           and all(p["species"] == "B" for p in parts) and len(parts) <= 2)
    try:
        pred = m.predict(setup)
    except ValueError as e:
        return rid, seps, dom, f"REFUSED: {e}", None
    obs = rs["samples"]
    n = min(len(pred), len(obs))
    P = np.array([[q["pos"] for q in pred[s]["particles"]] for s in range(n)])
    O = np.array([[q["pos"] for q in obs[s]["particles"]] for s in range(n)])
    tmax_err = max(abs(pred[s]["t"] - obs[s]["t"]) for s in range(n))
    rmse = math.sqrt(np.mean((P - O) ** 2)) / 10.0
    return rid, seps, dom, rmse, (n, obs[n - 1]["t"], tmax_err)


if __name__ == "__main__":
    for rid in RIDS:
        rid, seps, dom, rmse, extra = run(rid)
        if isinstance(rmse, str):
            print(rid, [round(s, 2) for s in seps], "in_domain" if dom else "OUT", rmse)
            continue
        n, tend, terr = extra
        print(f"{rid} seps={[round(s, 2) for s in seps]} {'in_domain' if dom else 'OUT'} "
              f"RMSE/L={rmse:.4f} bar={BAR:.3f} pass={rmse <= BAR} n={n} T={tend:.2f} t_mismatch={terr:.2e}")
