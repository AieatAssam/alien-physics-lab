"""Pre-registration (lab-c, round 2, 2027-01-01) for the C-C at-rest third-separation test.
Law C (nbody_pairlaw_stdlib.py, unchanged) predicts min separation and time of first sep < 0.3 for C-C at rest at r0 = 1.5 and 3.0.
Falsifier (pre-registered): law C is falsified for this pair if the measured first time of sep < 0.3 differs from law C's by more than 0.3,
or measured min separation differs from law C's by more than 0.3. Existing shape evidence: 2.5 slower than law C, 3.5 faster.
Usage: python3 -I prereg_cc_third_sep_2027-01-01.py <repo_root> <out_json>
"""
import json, math, sys, importlib.util
root, out_path = sys.argv[1], sys.argv[2]
import types
_src = open(root + "/labs/lab-c/analysis/nbody_pairlaw_stdlib.py").read()
_src = _src.rsplit("main()", 1)[0]  # the module runs its CLI on import; drop the final call
lawc = types.ModuleType("lawc"); exec(compile(_src, "nbody_pairlaw_stdlib", "exec"), lawc.__dict__)
res = {}
for r0 in (1.5, 3.0):
    x0 = 5.0 - r0 / 2
    parts = [{"species": "C", "pos": [x0, 5.0], "vel": [0.0, 0.0]},
             {"species": "C", "pos": [x0 + r0, 5.0], "vel": [0.0, 0.0]}]
    samples = lawc.simulate(parts, 2.0, 0.01)
    seps = [(round(i * 0.01, 6), math.dist(pos[0], pos[1])) for i, pos in enumerate(samples)]
    tmin, dmin = min(seps, key=lambda x: x[1])
    t03 = next((t for t, d in seps if d < 0.3), None)
    res[str(r0)] = {"r0": r0, "law_C_min_sep": round(dmin, 3), "law_C_t_min": round(tmin, 3), "law_C_t_first_sep_below_0.3": t03}
json.dump({"prereg": "2027-01-01 r2 lab-c, C-C at rest, r0 1.5 and 3.0, T 2, dt 0.01", "law_C": res}, open(out_path, "w"), indent=2)
print(json.dumps(res, indent=1))
