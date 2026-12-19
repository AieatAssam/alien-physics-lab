"""Screen far-tail designs for the (9/r)^1.5 tail vs flat and s0.7 (lab-a, 2026-12-19, round 3).
Designs: A-C and B-C at rest on opposite chamber corners (sep ~13.86, near the box diagonal max 14.14).
For each design: law-vs-law RMSE/L at T 30 (should be large so the run discriminates), and the
min/max pair separation along the run (should stay in the tail region r > 9 so the tail is what is tested).
Integrator: triple_additivity_2026-12-13.py (read-only). Run: python3 -I screen_far_corner_2026-12-19.py"""
import importlib.util, json, math

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", f"{ROOT}/labs/lab-a/analysis/triple_additivity_2026-12-13.py")
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
K_BASE = ta.K

def make_K(mult=1.0, p=0.0):
    def K(r):
        if r <= 9.0:
            return K_BASE(r)
        return 11.624 * mult * (9.0 / r) ** p
    return K

LAWS = {"flat": make_K(), "s07": make_K(mult=0.7), "p15": make_K(p=1.5)}

def req(parts, T=30.0, dt=0.05):
    return {"setup": {"particles": parts, "duration": T, "sample_dt": dt}}

def traj(law_req, K):
    ta.K = K
    out = ta.run(law_req)
    ta.K = K_BASE
    return out

def seps(traj_):
    ds = []
    for t, pos in traj_.items():
        ds.append(math.dist(pos[0], pos[1]))
    return min(ds), max(ds)

DESIGNS = {
    "AC corners rest": [{"species": "A", "pos": [0.2, 0.2], "vel": [0.0, 0.0]},
                        {"species": "C", "pos": [9.8, 9.8], "vel": [0.0, 0.0]}],
    "BC corners rest": [{"species": "B", "pos": [0.2, 0.2], "vel": [0.0, 0.0]},
                        {"species": "C", "pos": [9.8, 9.8], "vel": [0.0, 0.0]}],
    "AC corners rest, sep 13.2": [{"species": "A", "pos": [0.4, 0.4], "vel": [0.0, 0.0]},
                                  {"species": "C", "pos": [9.6, 9.0], "vel": [0.0, 0.0]}],
}

if __name__ == "__main__":
    for name, parts in DESIGNS.items():
        r = req(parts)
        print(f"== {name}: initial sep {math.dist(parts[0]['pos'], parts[1]['pos']):.2f}")
        trajs = {ln: traj(r, K) for ln, K in LAWS.items()}
        mn, mx = seps(trajs["p15"])
        print(f"   p15 law sep over run: min {mn:.2f} max {mx:.2f}")
        for a in LAWS:
            for b in LAWS:
                if a < b:
                    ta_ = trajs[a]; tb = trajs[b]
                    s = c = 0.0
                    for t in ta_:
                        if t in tb:
                            for i in range(2):
                                s += sum((ta_[t][i][k] - tb[t][i][k]) ** 2 for k in range(2)); c += 2
                    print(f"   law-vs-law {a} vs {b}: RMSE/L {math.sqrt(s / c) / ta.L:.4f}")
