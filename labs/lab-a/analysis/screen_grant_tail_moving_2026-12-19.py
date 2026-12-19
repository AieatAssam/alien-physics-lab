"""Screen candidate grant designs for the tail K(r>9) question (lab-a, 2026-12-19).
For each design: separation range under the flat-tail law, and the T30 RMSE/L between the flat-tail
law and tail alternatives (swap ta.K for r>9). Run: python3 -I screen_grant_tail_moving_2026-12-19.py"""
import importlib.util, math, copy
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", f"{ROOT}/labs/lab-a/analysis/triple_additivity_2026-12-13.py")
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
K_flat = ta.K
def make_K(mode):
    def K(r):
        if r <= 9: return K_flat(r)
        if mode == "flat": return K_flat(9)
        if mode == "9/r": return K_flat(9) * 9 / r
        if mode == "(9/r)^2.5": return K_flat(9) * (9 / r) ** 2.5
        if mode == "x1.3": return 1.3 * K_flat(9)
        if mode == "x0.7": return 0.7 * K_flat(9)
    return K
def part(sp, pos, vel): return {"species": sp, "pos": pos, "vel": vel}
designs = {
  "AC_rest_ref": [part("A",[0.6,1.5],[0,0]), part("C",[9.6,7.0],[0,0])],
  "AC_C_outward": [part("A",[0.6,1.5],[0,0]), part("C",[9.6,7.0],[0.3,0.0])],
  "AC_tangential": [part("A",[0.6,1.5],[0,0.3]), part("C",[9.6,7.0],[0.0,-0.3])],
  "AC_A_outward": [part("A",[0.6,1.5],[-0.3,0.0]), part("C",[9.6,7.0],[0.0,0.0])],
  "BC_outward_C": [part("B",[0.5,2.0],[0,0]), part("C",[9.5,8.0],[0.3,0.0])],
}
for name, parts in designs.items():
    req = {"setup": {"particles": parts, "duration": 30.0, "sample_dt": 0.05}}
    ta.K = K_flat; base = ta.run(req)
    seps = [math.dist(base[t][0], base[t][1]) for t in base]
    res = {}
    for mode in ["9/r", "(9/r)^2.5", "x1.3", "x0.7"]:
        ta.K = make_K(mode); alt = ta.run(req)
        # RMSE/L between flat-tail law and alternative, T30
        s = c = 0.0
        for t in base:
            for i in range(2):
                s += (base[t][i][0]-alt[t][i][0])**2 + (base[t][i][1]-alt[t][i][1])**2; c += 2
        res[mode] = math.sqrt(s/c)/ta.L
    ta.K = K_flat
    print(f"{name:14s} sep {min(seps):.2f}-{max(seps):.2f} " + " ".join(f"{k}:{v:.3f}" for k,v in res.items()))
