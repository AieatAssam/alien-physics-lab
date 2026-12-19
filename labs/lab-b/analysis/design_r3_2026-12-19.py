# Round-3 wall-free bound-orbit designs under the flat law (lawlib). Writes design json and request files.
# Usage: python3 -I design_r3_2026-12-19.py <repo_root>
import sys, math, json, os
root = sys.argv[1]
sys.path.insert(0, root + "/labs/lab-b/analysis")
import lawlib as lw
CX = CY = 5.0

def equal_circ(sp, r):
    a_mag = lw.Q[sp] ** 2 * lw.K(r) / r ** lw.P / lw.M[sp]
    v = math.sqrt(a_mag * (r / 2.0))
    return [[CX - r/2, CY], [CX + r/2, CY]], [[0.0, -v], [0.0, v]], [sp, sp]

def mixed_circ(sa, sb, r):
    f = abs(lw.Q[sa] * lw.Q[sb]) * lw.K(r) / r ** lw.P          # force magnitude (equal and opposite)
    w2 = f * (1/lw.M[sa] + 1/lw.M[sb]) / r                      # common angular frequency squared
    rA = f / (lw.M[sa] * w2); rB = f / (lw.M[sb] * w2)
    w = math.sqrt(w2)
    return [[CX - rA, CY], [CX + rB, CY]], [[0.0, -w*rA], [0.0, w*rB]], [sa, sb]

def check(pos, vel, sp, T=30.0, dt=0.02):
    times = [k*dt for k in range(int(T/dt)+1)]
    pred = lw.simulate(pos, vel, sp, times, "flat", 0.002)
    seps = [math.dist(p[0], p[1]) for p in pred]
    wall = min(min(q[k], 10-q[k]) for p in pred for q in p for k in range(2))
    return min(seps), max(seps), wall

designs = {
    "001": ("B-B circular, separation 5.0, centred (5,5)", equal_circ("B", 5.0)),
    "002": ("C-C circular, separation 3.2, centred (5,5)", equal_circ("C", 3.2)),
    "003": ("A-B mixed circular about the centre of mass, separation 3.2, centred (5,5)", mixed_circ("A", "B", 3.2)),
}
out = {}
for k, (desc, (pos, vel, sp)) in designs.items():
    mn, mx, wall = check(pos, vel, sp)
    print(k, desc, "| pred sep min %.3f max %.3f | min wall %.2f" % (mn, mx, wall))
    print("   pos", [[round(c, 4) for c in p] for p in pos], "vel", [[round(c, 5) for c in v] for v in vel])
    out[k] = {"desc": desc, "pos": pos, "vel": vel, "species": sp, "pred_sep_min": mn, "pred_sep_max": mx, "min_wall": wall}
json.dump(out, open(root + "/out/labs/lab-b/analysis/design_r3_2026-12-19.json", "w"), indent=1)
