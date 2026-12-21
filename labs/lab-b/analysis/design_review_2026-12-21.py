# lab-b: check candidate review designs with the paper's own predict(). Prints predicted min pair separation and wall use.
# Usage: python3 -I design_review_2026-12-21.py <repo_root>
import sys, os, json, math, importlib.util
root = sys.argv[1]
def load(pid):
    spec = importlib.util.spec_from_file_location("m_" + pid.replace("-", "_"), os.path.join(root, "papers", pid, "model.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def check(mod, name, particles, T, dt):
    setup = {"particles": particles, "duration": T, "sample_dt": dt}
    out = mod.predict(setup)
    mins = 99.0; mins_t = None; wall = 0; maxspeed = 0.0
    for s in out:
        ps = s["particles"]
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                r = math.dist(ps[i]["pos"], ps[j]["pos"])
                if r < mins: mins, mins_t = r, s["t"]
    print("%-28s N=%d T=%g minsep_pred=%.2f at t=%s final_pos=%s" % (name, len(particles), T, mins, mins_t,
          [[round(c, 2) for c in p["pos"]] for p in out[-1]["particles"]]))
    return mins

p52 = load("P-0052"); p51 = load("P-0051")
def P(sp, pos, vel): return {"species": sp, "pos": pos, "vel": vel}
# P-0052 candidates: N=4 mixed, pairwise distances in [5,9], moving, clean
cands52 = {
 "sq5.5_spin_A_B_C_B": [P("A",[2.0,2.0],[0.0,0.0]),P("B",[7.5,2.0],[0,0]),P("C",[7.5,7.5],[0,0]),P("B",[2.0,7.5],[0,0])],
 "sq5.5_drift_ABCA": [P("A",[2.0,2.0],[0.4,0.0]),P("B",[7.5,2.0],[0.0,0.4]),P("C",[7.5,7.5],[-0.4,0.0]),P("A",[2.0,7.5],[0.0,-0.4])],
 "sq5.5_tang_ACBC": [P("A",[2.0,2.0],[0.25,-0.25]),P("C",[7.5,2.0],[0.25,0.25]),P("B",[7.5,7.5],[-0.25,0.25]),P("C",[2.0,7.5],[-0.25,-0.25])],
}
for k, v in cands52.items():
    check(p52, "P52 " + k, v, 30.0, 0.05)
# P-0051 candidates: A-C pair, sep 1.5-7
cands51 = {
 "AC_sep1.5_head_on_v2": [P("A",[4.25,5.0],[2.0,0.0]),P("C",[5.75,5.0],[-2.0,0.0])],
 "AC_sep1.5_tangential_v1.5": [P("A",[5.0,5.0],[0.0,1.5]),P("C",[6.5,5.0],[0.0,-1.5])],
 "AC_sep7_A_fast_v3": [P("A",[1.5,5.0],[3.0,0.0]),P("C",[8.5,5.0],[0.0,0.0])],
}
for k, v in cands51.items():
    check(p51, "P51 " + k, v, 30.0, 0.05)
