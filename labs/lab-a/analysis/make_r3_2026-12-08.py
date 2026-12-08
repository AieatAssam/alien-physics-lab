"""Lab-a round 3 (2026-12-08): write research requests 001-011 under out/requests/2026-12-08/r3/lab-a/.

Design rationale and pre-registered rule are in NOTEBOOK.md (Round 3 section). Designs:
  001/002  A-B-B trio, speed 0.9 tangential, T=10   (model: pairs stay >= 5 until t~11.6)
  003/004  A-B-C trio, speed 0.9 tangential, T=6    (model: pairs stay >= 5 until t~6.8)
  005/006  B-B circular pair, r=7, T=30 (repeat)
  007/008  A-A circular pair, r=7, T=30 (repeat)
  009      A-B circular pair, r=5.5, T=30
  010      A-B-C-B square, side 6.3, speed 0.3, T=5
  011      A-A-B-B square, side 6.3, speed 0.3, T=5
Run: python3 -I labs/lab-a/analysis/make_r3_2026-12-08.py
"""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p44", os.path.join(ROOT, "papers/P-0044/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
DT = 0.05
OUT = os.path.join(ROOT, "out/requests/2026-12-08/r3/lab-a")

def cost(n, T, k=0.02):
    return 1 + k * n * T

def tang(pos, c, s):
    out = []
    for x, y in pos:
        rx, ry = x - c[0], y - c[1]; r = math.hypot(rx, ry)
        out.append([-ry / r * s, rx / r * s])
    return out

def circ_pair(sa, sb, r, c=(5.0, 5.0)):
    """Model-circular pair along x, centred on c. Returns species, pos, vel (COM at rest)."""
    qa, qb = m.Q[sa], m.Q[sb]; ma, mb = m.M[sa], m.M[sb]; M = ma + mb
    K = m._k(r)
    F = qa * qb * K / r ** m.P
    a_rel = abs(F) * (1 / ma + 1 / mb)
    v_rel = math.sqrt(r * a_rel)
    pos = [[c[0] - mb / M * r, c[1]], [c[0] + ma / M * r, c[1]]]
    vel = [[0.0, -mb / M * v_rel], [0.0, ma / M * v_rel]]
    return [sa, sb], pos, vel, v_rel

def trio_setup(species, speed):
    R = 6 / math.sqrt(3); c = (5.0, 5.0)
    pos = [[c[0], c[1] + R], [c[0] - 3.0, c[1] - R / 2], [c[0] + 3.0, c[1] - R / 2]]
    return species, pos, tang(pos, c, speed)

def square_setup(species, speed):
    h = 6.3 / 2; c = (5.0, 5.0)
    pos = [[c[0] - h, c[1] - h], [c[0] + h, c[1] - h], [c[0] + h, c[1] + h], [c[0] - h, c[1] + h]]
    return species, pos, tang(pos, c, speed)

def min_max_sep(species, pos, vel, T):
    p, v = [list(x) for x in pos], [list(x) for x in vel]
    lo, hi = 1e9, 0.0; t = 0.0; n = int(round(T / DT))
    for i in range(1, n + 1):
        target = round(i * DT, 9)
        while t < target - 1e-12:
            h = min(m.H, target - t); p, v = m._step(p, v, species, h); t += h
        t = target
        for a in range(len(p)):
            for b in range(a + 1, len(p)):
                d = math.dist(p[a], p[b]); lo = min(lo, d); hi = max(hi, d)
    return lo, hi

def dist_range(pos):
    return min(math.dist(pos[i], pos[j]) for i in range(len(pos)) for j in range(i+1, len(pos))), \
           max(math.dist(pos[i], pos[j]) for i in range(len(pos)) for j in range(i+1, len(pos)))

designs = []
def add(tag, purpose, species, pos, vel, T):
    designs.append((tag, purpose, species, pos, vel, T))

sp, p, v = trio_setup(["A", "B", "B"], 0.9)
add("ABB_trio_s09_T10", "Moving mixed A-B-B trio, tangential speed 0.9, T=10. Pre-registered: law RMSE/L <= 0.010 and zero-K null >= 0.010 worse.", sp, p, v, 10.0)
add("ABB_trio_s09_T10_rep", "Exact repeat of ABB_trio_s09_T10 (noise independence).", sp, p, v, 10.0)
sp, p, v = trio_setup(["A", "B", "C"], 0.9)
add("ABC_trio_s09_T6", "Moving mixed A-B-C trio, tangential speed 0.9, T=6 (inside pre-collapse window). Pre-registered as above.", sp, p, v, 6.0)
add("ABC_trio_s09_T6_rep", "Exact repeat of ABC_trio_s09_T6.", sp, p, v, 6.0)
sp, p, v, vr = circ_pair("B", "B", 7.0)
add("BB_circ_r7_T30", f"B-B model-circular pair at r=7, v_rel={vr:.4f}, T=30 (long-time B-B; untested beyond 10).", sp, p, v, 30.0)
add("BB_circ_r7_T30_rep", "Exact repeat of BB_circ_r7_T30.", sp, p, v, 30.0)
sp, p, v, vr = circ_pair("A", "A", 7.0)
add("AA_circ_r7_T30", f"A-A model-circular pair at r=7, v_rel={vr:.4f}, T=30 (long-time A-A; untested beyond 3).", sp, p, v, 30.0)
add("AA_circ_r7_T30_rep", "Exact repeat of AA_circ_r7_T30.", sp, p, v, 30.0)
sp, p, v, vr = circ_pair("A", "B", 5.5)
add("AB_circ_r5.5_T30", f"A-B model-circular pair at r=5.5, v_rel={vr:.4f}, T=30 (low end of table at long time).", sp, p, v, 30.0)
add("AB_circ_r5.5_T30_rep", "Exact repeat of AB_circ_r5.5_T30.", sp, p, v, 30.0)
sp, p, v = square_setup(["A", "B", "C", "B"], 0.3)
add("ABCB_square_T3", "Mixed four-particle square, side 6.3 (pairs 6.3 and 8.91), speed 0.3, T=3. Tests N=4 mixed, all pairs in [5,9].", sp, p, v, 3.0)
add("ABCB_square_T3_rep", "Exact repeat of ABCB_square_T3.", sp, p, v, 3.0)
sp, p, v = square_setup(["A", "A", "B", "B"], 0.3)
add("AABB_square_T3", "Four-particle square, side 6.3, species A,A,B,B, speed 0.3, T=3.", sp, p, v, 3.0)
add("AABB_square_T3_rep", "Exact repeat of AABB_square_T3.", sp, p, v, 3.0)

os.makedirs(OUT, exist_ok=True)
total = 0.0
for i, (tag, purpose, sp, pos, vel, T) in enumerate(designs, start=1):
    lo_d, hi_d = dist_range(pos)
    assert 5.0 <= lo_d and hi_d <= 9.0 + 1e-9, (tag, lo_d, hi_d)
    assert all(0 <= x <= 10 and 0 <= y <= 10 for x, y in pos), tag
    lo, hi = min_max_sep(sp, pos, vel, T)
    c = cost(len(sp), T); total += c
    rid = f"2026-12-08/r3/lab-a/{i:03d}"
    req = {
        "request_id": rid, "lab": "lab-a", "account": "research",
        "purpose": f"[{tag}] " + purpose,
        "setup": {"particles": [{"species": s, "pos": [round(p_[0], 6), round(p_[1], 6)], "vel": [round(v_[0], 6), round(v_[1], 6)]}
                               for s, p_, v_ in zip(sp, pos, vel)],
                  "duration": T, "sample_dt": DT},
        "instruments": ["tracker", "census"],
    }
    with open(os.path.join(OUT, f"{i:03d}.json"), "w") as f:
        json.dump(req, f, indent=2); f.write("\n")
    print(f"{i:03d} {tag:22s} N={len(sp)} T={T:4.1f} cost={c:.2f} init-sep [{lo_d:.2f},{hi_d:.2f}] model-sep over run [{lo:.2f},{hi:.2f}]")
print(f"total cost {total:.2f} of 32.24 remaining")
