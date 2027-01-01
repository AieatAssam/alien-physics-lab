"""Pre-registration (round 2, 2027-01-01): research runs in P-0059's untested band, N = 5, 6, 7, all pairs in [1.0, 3.5]
(min pair <= 1.5), speeds <= 0.6 per component, T 30, sample_dt 0.1. Predictions come from P-0059 predict() (lab-b, unchanged).
Written BEFORE any request is filed. Output: prereg_2027-01-01_r2.json and setups are in the same file."""
import importlib.util, json, math, random, sys
from pathlib import Path
REPO = Path("/home/runner/work/alien-physics-lab/alien-physics-lab")
spec = importlib.util.spec_from_file_location("p0059", REPO / "papers/P-0059/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

def gen(n, seed, species):
    rng = random.Random(seed)
    for _ in range(200000):
        pts = []
        while len(pts) < n:
            c = (rng.uniform(2.5, 7.5), rng.uniform(2.5, 7.5))
            if all(math.dist(c, p) >= 1.0 for p in pts) and all(math.dist(c, p) <= 3.5 for p in pts):
                pts.append(c)
        seps = [math.dist(pts[i], pts[j]) for i in range(n) for j in range(i+1, n)]
        if min(seps) <= 1.5 and min(seps) >= 1.0 and max(seps) <= 3.5:
            vel = [(round(rng.uniform(-0.6, 0.6), 3), round(rng.uniform(-0.6, 0.6), 3)) for _ in range(n)]
            return [{"species": species[i], "pos": [round(pts[i][0], 4), round(pts[i][1], 4)], "vel": list(vel[i])} for i in range(n)]
    raise RuntimeError("no setup")

designs = {
    "N5": (gen(5, 11, "ABCAB"), "ABCAB"),
    "N6": (gen(6, 12, "ABCABC"), "ABCABC"),
    "N7": (gen(7, 13, "ABCABCA"), "ABCABCA"),
}
out = {"date": "2027-01-01", "round": "r2", "lab": "lab-keystone", "model": "P-0059",
       "written_before_filing": True, "entries": {}}
for key, (parts, _) in designs.items():
    setup = {"particles": parts, "duration": 30.0, "sample_dt": 0.1}
    pred = m.predict(setup)
    pts = [p["pos"] for p in parts]
    seps = [math.dist(pts[i], pts[j]) for i in range(len(pts)) for j in range(i+1, len(pts))]
    # minimum predicted separation over run
    min_pred = min(math.dist(a["pos"], b["pos"]) for s in pred for i, a in enumerate(s["particles"]) for b in s["particles"][i+1:])
    out["entries"][key] = {
        "N": len(parts), "species": "".join(p["species"] for p in parts),
        "min_initial_pair": round(min(seps), 4), "max_initial_pair": round(max(seps), 4),
        "max_speed_component": max(abs(c) for p in parts for c in p["vel"]),
        "pred_min_sep_over_run": round(min_pred, 4),
        "cost_est": round(1 + 0.02 * len(parts) * 30.0, 2),
        "setup": setup,
        "pred_final": pred[-1]["particles"],
        "pred_t2_pos": next(s for s in pred if abs(s["t"] - 2.0) < 1e-9)["particles"],
    }
    print(key, len(parts), "min_init", round(min(seps), 3), "max_init", round(max(seps), 3), "pred_min_sep", round(min_pred, 3), "cost", out["entries"][key]["cost_est"])
(REPO / "out/labs/lab-keystone/analysis/prereg_2027-01-01_r2.json").write_text(json.dumps(out, indent=1))
print("total cost est", round(sum(e["cost_est"] for e in out["entries"].values()), 2))
