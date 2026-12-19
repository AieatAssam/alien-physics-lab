"""Screen same-species circular orbits at r0 9.4 (outside the tail edge at 9) for lab-a 2026-12-19.
Circular speed set from the p1.5 tail law: v^2 = K(r) / (2 r^1.5) * (q_i q_j / m) ...; A-A: q^2/m = 1/1,
B-B: q^2/m = 0.25/0.72. Each particle sits at (5 -/+ r/2, 5), velocities tangential (+y / -y).
Reports min/max separation (tail must govern: min > 9) and law-vs-law RMSE/L at T 30.
Integrator: triple_additivity_2026-12-13.py (read-only). Run: python3 -I screen_samespecies_tail_2026-12-19.py"""
import importlib.util, math
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", f"{ROOT}/labs/lab-a/analysis/triple_additivity_2026-12-13.py")
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
K_BASE = ta.K
def make_K(mult=1.0, p=0.0):
    def K(r):
        if r <= 9.0: return K_BASE(r)
        return 11.624 * mult * (9.0 / r) ** p
    return K
LAWS = {"flat": make_K(), "s07": make_K(mult=0.7), "p15": make_K(p=1.5)}
R0 = 9.4
def K_p15(r): return make_K(p=1.5)(r)
def pair(sp, qm):
    # circular speed from the p1.5 law: a = qm*K/r^2.5 per particle, centripetal a = v^2/(r/2)
    v = math.sqrt(qm * K_p15(R0) / (2 * R0 ** 1.5))
    x1, x2 = 5 - R0 / 2, 5 + R0 / 2
    return [{"species": sp, "pos": [x1, 5.0], "vel": [0.0, v]},
            {"species": sp, "pos": [x2, 5.0], "vel": [0.0, -v]}]
# qm = q_i q_j / m_i : A-A 1/1, B-B 0.25/0.72
DESIGNS = {"AA circ 9.4": pair("A", 1.0), "BB circ 9.4": pair("B", 0.25 / 0.72)}
if __name__ == "__main__":
    for name, parts in DESIGNS.items():
        req = {"setup": {"particles": parts, "duration": 30.0, "sample_dt": 0.05}}
        print(f"== {name}: v={parts[0]['vel'][1]:.4f}, init sep {math.dist(parts[0]['pos'], parts[1]['pos']):.2f}")
        trajs = {}
        for ln, K in LAWS.items():
            ta.K = K; trajs[ln] = ta.run(req); ta.K = K_BASE
        ds = [math.dist(p[0], p[1]) for p in trajs["p15"].values()]
        print(f"   p15 sep over run: min {min(ds):.2f} max {max(ds):.2f}")
        names = list(LAWS)
        for i in range(3):
            for j in range(i + 1, 3):
                a, b = trajs[names[i]], trajs[names[j]]
                s = c = 0.0
                for t in a:
                    if t in b:
                        for k in range(2):
                            for d in range(2):
                                s += (a[t][k][d] - b[t][k][d]) ** 2; c += 1
                print(f"   {names[i]} vs {names[j]}: RMSE/L {math.sqrt(s / c) / 10.0:.4f}")
