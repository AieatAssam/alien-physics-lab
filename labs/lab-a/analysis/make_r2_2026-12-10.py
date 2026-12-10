"""Design lab-a round-2 research requests for 2026-12-10 (research account, tracker, T=30, sample_dt 0.05).
Screens each design with the pair law (score_generic_2026-12-10.simulate) before writing request files.
Pre-registered rule: law RMSE/L <= 0.010 over full run AND null (K=0) worse by >= 0.010.
Run: python3 -I out/labs/lab-a/analysis/make_r2_2026-12-10.py [--write]
"""
import importlib.util, json, math, os, sys
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
WRITE = "--write" in sys.argv
sys.argv = sys.argv[:1]
spec = importlib.util.spec_from_file_location("s", os.path.join(ROOT, "out/labs/lab-a/analysis/score_generic_2026-12-10.py"))
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)

def ab_setup(f, r_gap, base):
    # base = 2026-12-08 r2 002 (circular AB at r=8); scale its relative velocity by f (zero total momentum kept)
    pA, pB = base["particles"]
    return {"particles": [
        {"species": "A", "pos": [1.651163, 5.0], "vel": [0.0, -0.352484 * f]},
        {"species": "B", "pos": [9.651163, 5.0], "vel": [0.0, 0.489562 * f]}],
        "duration": 30.0, "sample_dt": 0.05}

base8 = json.load(open(f"{ROOT}/requests/2026-12-08/r2/lab-a/002.json"))["setup"]
base6 = json.load(open(f"{ROOT}/requests/2026-12-08/r2/lab-a/001.json"))["setup"]

def screen(setup):
    req = {"setup": setup}
    out = S.simulate(req, False)
    seps = [math.dist(v[0], v[1]) for v in out.values()]
    null = S.simulate(req, True)
    return min(seps), max(seps), len(out)

designs = []
# 1) repeats of the two circular AB runs (one more each)
designs.append(("AB circular r=6 repeat of 2026-12-08 r2 001", base6))
designs.append(("AB circular r=8 repeat of 2026-12-08 r2 002", base8))
# 2) mild eccentric AB at r0=8 (relative tangential speed x f); screen f
for f in (1.00, 1.02, 1.04, 1.06):
    st = ab_setup(f, 8, base8)
    mn, mx, n = screen(st)
    print(f"AB ecc r0=8 f={f}: min sep {mn:.3f} max {mx:.3f} samples {n}")
