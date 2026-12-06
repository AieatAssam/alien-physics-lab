"""Score round-1 long-duration pre-registration (lab-c, 2026-12-06 r1 requests 001-006).

Uses the same law (P-0036 pair law, prereg module rk4_run) and the same window rule as
labs/lab-c/analysis/prereg_long_moving_2026-12-06.py. Rule fixed before data were read.
Usage: python3 -I score_prereg_long_2026-12-06.py <repo_root> <prereg_module_path>
"""
import importlib.util, json, math, os, sys

repo, prereg_path = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("prereg", prereg_path)
pr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pr)
src = os.path.join(os.path.dirname(os.path.abspath(prereg_path)), "prereg_long_moving_2026-12-06.py")
# reuse the design list and window rule verbatim from the pre-registration script
ns = {"__file__": src}
code = open(src).read()
head = code.split("out = {}")[0]
sys.argv = [sys.argv[0], repo, prereg_path]
exec(compile(head, src, "exec"), ns)
DESIGNS, L, T, DT = ns["DESIGNS"], 10.0, ns["T"], ns["DT"]
window_end = ns["window_end"]
BAR, L_L = 0.021, 1.5

rows = []
for d in DESIGNS:
    rp = os.path.join(repo, "results", "2026-12-06", "r1", "lab-c", d["id"] + ".json")
    res = json.load(open(rp))
    if res.get("events"):
        print(d["id"], "events:", res["events"])
    law, msep = pr.rk4_run(d["pos"], d["vel"], d["sp"], True, T=T, dt=DT)
    free, _ = pr.rk4_run(d["pos"], d["vel"], d["sp"], False, T=T, dt=DT)
    tend = window_end(law, None)
    lawmap = {round(s["t"], 6): s["pos"] for s in law}
    freemap = {round(s["t"], 6): s["pos"] for s in free}
    se_law = se_free = 0.0
    n = 0
    n_free = 0
    tmax = 0.0
    for s in res["samples"]:
        t = round(s["t"], 6)
        if t <= 0 or t > tend + 1e-9 or t not in lawmap:
            continue
        for p in s["particles"]:
            mp = lawmap[t][p["id"]]
            fp = freemap[t][p["id"]]
            for k in range(2):
                se_law += (p["pos"][k] - mp[k]) ** 2
                se_free += (p["pos"][k] - fp[k]) ** 2
                n += 1
        tmax = max(tmax, t)
    rmse_law = math.sqrt(se_law / n) / L
    rmse_free = math.sqrt(se_free / n) / L
    rows.append((d["id"], d["name"], tend, tmax, rmse_law, rmse_free, abs(rmse_law - rmse_free)))
    print(f"{d['id']} window_end={tend:.2f} scored_to={tmax:.2f} RMSE/L law={rmse_law:.4f} "
          f"free={rmse_free:.4f} diff={abs(rmse_law - rmse_free):.4f} "
          f"{'WITHIN' if rmse_law <= BAR else 'ABOVE'} {'LEN_OK' if tmax >= L_L else 'SHORT'}")

within = sum(1 for r in rows if r[4] <= BAR and r[3] >= L_L)
above = sum(1 for r in rows if r[4] > BAR)
matters = sum(1 for r in rows if r[6] >= 0.012)
print("within bar (and window>=1.5):", within, "of", len(rows))
print("above bar:", above, " force-matters (>=0.012):", matters)
if within >= 5 and matters >= 4:
    verdict = "SUPPORTED"
elif above >= 3:
    verdict = "REFUTED"
else:
    verdict = "INCONCLUSIVE"
print("VERDICT (pre-registered rule):", verdict)
