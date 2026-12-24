"""Lab-a (Plumbline), 2026-12-24 round 2: pre-registered law predictions for research designs.
Loads the current pair-sum law from the lab's repo analysis file (read-only) and prints
min separation and final separation for each design. Run: python3 -I design_2026-12-24_r2.py"""
import importlib.util, math, json, sys
LAW_PATH = "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis/design_2026-12-23_r3.py"
spec = importlib.util.spec_from_file_location("law", LAW_PATH)
law = importlib.util.module_from_spec(spec); spec.loader.exec_module(law)

def pair(s1, p1, v1, s2, p2, v2, T, dt):
    return {"particles": [{"species": s1, "pos": p1, "vel": v1}, {"species": s2, "pos": p2, "vel": v2}],
            "duration": T, "sample_dt": dt}

DESIGNS = {
    "AB_pass_0p39": pair("A", [2.5, 5.0], [0.0, -0.4], "B", [7.5, 5.0], [0.0, 0.4], 8.0, 0.01),
    "AC_rest_0p5": pair("A", [4.0, 5.0], [0, 0], "C", [4.5, 5.0], [0, 0], 1.0, 0.01),
    "AC_rest_0p7": pair("A", [4.0, 5.0], [0, 0], "C", [4.7, 5.0], [0, 0], 1.0, 0.01),
    "BC_rest_0p5": pair("B", [4.0, 5.0], [0, 0], "C", [4.5, 5.0], [0, 0], 1.0, 0.01),
    "BC_rest_0p7": pair("B", [4.0, 5.0], [0, 0], "C", [4.7, 5.0], [0, 0], 1.0, 0.01),
    "AB_rest_0p5": pair("A", [4.0, 5.0], [0, 0], "B", [4.5, 5.0], [0, 0], 1.0, 0.01),
}
out = {}
for name, s in DESIGNS.items():
    traj = law.run(s)
    ts = sorted(traj)
    seps = [(math.dist(traj[t][0], traj[t][1]), t) for t in ts]
    mn = min(seps)
    out[name] = {"min_sep": round(mn[0], 4), "t_min": round(mn[1], 2), "sep_end": round(seps[-1][0], 4)}
    print(name, out[name])
json.dump(out, open(__file__.replace(".py", "_predictions.json"), "w"), indent=2)
