"""Score lab-c round-2 research runs 001-003 (repulsive pairs, T 10) against the P-0036 pair law.

Pre-registered rule (labs/lab-c/analysis NOTEBOOK, H-repulsive-long): refuted if RMSE/L > 0.021 on two
or more runs. Law: rk4_run(law_on=True) from the 2026-12-05 pre-registration module (unchanged).
Usage: python3 -I score_repulsive_r2_2026-12-06.py <repo_root> <rk4_module_path>
"""
import importlib.util, json, math, os, sys

repo, mod_path = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("rk4mod", mod_path)
pr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pr)
L, BAR = 10.0, 0.021
rows = []
for rid in ["001", "002", "003"]:
    req = json.load(open(os.path.join(repo, "requests/2026-12-06/r2/lab-c", rid + ".json")))
    res = json.load(open(os.path.join(repo, "results/2026-12-06/r2/lab-c", rid + ".json")))
    parts = req["setup"]["particles"]
    pos = [p["pos"] for p in parts]; vel = [p["vel"] for p in parts]; sp = [p["species"] for p in parts]
    law, msep = pr.rk4_run(pos, vel, sp, True, T=req["setup"]["duration"], dt=req["setup"]["sample_dt"])
    sq = n = 0; mind = 1e9
    for s, m in zip(law, res["samples"]):
        assert abs(s["t"] - m["t"]) < 1e-9
        for i, p in enumerate(s["pos"]):
            for k in range(2):
                e = p[k] - m["particles"][i]["pos"][k]; sq += e * e; n += 1
        mind = min(mind, math.dist(m["particles"][0]["pos"], m["particles"][1]["pos"]))
    r = math.sqrt(sq / n) / L
    rows.append((rid, "".join(sp), round(r, 5), r > BAR, round(mind, 3)))
    print(f"{rid} species={''.join(sp)} RMSE/L={r:.5f} above_bar={r > BAR} meas_min_sep={mind:.3f} pred_min_sep={msep:.3f}")
nref = sum(x[3] for x in rows)
print("REFUTED (>=2 above bar)" if nref >= 2 else "NOT REFUTED (fewer than 2 above bar)")
