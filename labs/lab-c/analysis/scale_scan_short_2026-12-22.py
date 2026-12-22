"""Best-fit multiplicative scale s on the P-0036 K table, per 2-body short-range run.
s multiplies every K node (so force = s * K * q q / r^2.5). Reports RMSE/L over window tmax for s in a grid.
Usage: python3 -I scale_scan_short_2026-12-22.py <repo_root> <tmax> <req_rel> <res_rel> [<req_rel> <res_rel> ...]"""
import importlib.util, json, math, os, sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("scorer", os.path.join(here, "score_r3_2026-12-22.py"))
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)

root, tmax = sys.argv[1], float(sys.argv[2])
args = sys.argv[3:]
base = list(S.K_TAB)
grid = [round(0.5 + 0.02 * i, 2) for i in range(36)]  # 0.50 .. 1.20

for i in range(0, len(args), 2):
    req = json.load(open(f"{root}/{args[i]}")); res = json.load(open(f"{root}/{args[i+1]}"))
    setup = req["setup"]; ps = setup["particles"]
    samples = res["samples"]
    best = None; row = []
    for s in grid:
        S.K_TAB[:] = [s * k for k in base]
        pred = S.simulate(ps, setup["duration"], setup["sample_dt"], h=0.002)
        se = 0.0; cnt = 0
        for k, smp in enumerate(samples):
            if smp["t"] > tmax + 1e-9 or k >= len(pred):
                break
            for p in smp["particles"]:
                q = pred[k][p["id"]]
                se += (p["pos"][0] - q[0]) ** 2 + (p["pos"][1] - q[1]) ** 2; cnt += 1
        e = math.sqrt(se / cnt) / 10.0
        row.append((s, e))
        if best is None or e < best[1]:
            best = (s, e)
    S.K_TAB[:] = base
    sp = "".join(p["species"] for p in ps)
    d0 = math.dist(ps[0]["pos"], ps[1]["pos"]) if len(ps) == 2 else float("nan")
    one = dict(row)[1.0]
    print(f"{req['request_id']} species {sp} r0 {d0:.2f} tmax {tmax}: best s {best[0]:.2f} RMSE/L {best[1]:.4f}; at s=1.00 {one:.4f}")
    print("   " + " ".join(f"{s:.2f}:{e:.4f}" for s, e in row[::3]))
