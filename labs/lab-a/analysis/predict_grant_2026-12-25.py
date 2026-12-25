"""Lab-a: H2 (K x0.6 below r=5) and H1 (frozen) predictions for the proposed grant setup (A-C repulsive pair, rest, sep 0.6, T 8).
Run: python3 -I predict_grant_2026-12-25.py"""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("law", os.path.join(ROOT, "labs/lab-a/analysis/design_2026-12-23_r3.py"))
law = importlib.util.module_from_spec(spec); spec.loader.exec_module(law)
K0 = law.K
setup = {"particles": [{"species": "A", "pos": [4.7, 5.0], "vel": [0.0, 0.0]},
                       {"species": "C", "pos": [5.3, 5.0], "vel": [0.0, 0.0]}],
         "duration": 8.0, "sample_dt": 0.01}
for name, s in [("H1", 1.0), ("H2", 0.6)]:
    law.K = (lambda r, s=s: s * K0(r) if r < 5 else K0(r))
    traj = law.run(setup)
    t_end = max(traj); seps = [math.dist(traj[t][0], traj[t][1]) for t in sorted(traj)]
    print(name, "sep at t=1,4,8:", [round(math.dist(traj[round(t,9)][0], traj[round(t,9)][1]),3) for t in (1.0, 4.0, 8.0) if round(t,9) in traj],
          "min sep:", round(min(seps),3), "max sep:", round(max(seps),3))
