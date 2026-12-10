# Final geometry checks for the 2026-12-10 round-2 requests (lab-c).
# Usage: python3 out/labs/lab-c/analysis/design_final_2026-12-10.py <repo_root>
import math, sys, importlib.util
sys.argv = sys.argv[:2]
exec(open(__file__.replace("design_final", "design")).read().split('print("(a)')[0])  # reuse P-0036 helpers
spec = importlib.util.spec_from_file_location("p45", f"{ROOT}/papers/P-0045/model.py")
p45 = importlib.util.module_from_spec(spec); spec.loader.exec_module(p45)

def run45(parts, T=30.0, dt=0.025):
    setup = {"particles": [{"species": s, "pos": p, "vel": v} for s, p, v in parts], "duration": T, "sample_dt": dt}
    out = p45.predict(setup)
    pos = [[q["pos"] for q in s["particles"]] for s in out]
    seps = [math.dist(a[0], a[1]) for a in pos]
    k = min(range(len(seps)), key=lambda i: seps[i])
    tc = next((out[i]["t"] for i in range(len(seps)) if seps[i] < 6.5), None)
    return seps[0], seps[k], out[k]["t"], tc, seps[-1]

# (a) P-0045 review candidates (all B-B, initial sep in [7, 8.5])
rev = {
 "V1 head-in v0.5 each, sep 8.45": [("B", [0.775, 5.0], [0.5, 0.0]), ("B", [9.225, 5.0], [-0.5, 0.0])],
 "V2 rest infall, sep 8.45":       [("B", [0.775, 5.0], [0.0, 0.0]), ("B", [9.225, 5.0], [0.0, 0.0])],
 "V3 sub-circular tangential 0.5x, sep 8.45": [("B", [0.775, 5.0], [0.0, 0.15]), ("B", [9.225, 5.0], [0.0, -0.15])],
 "V4 outward fast v1.5 each, sep 7.05": [("B", [1.475, 5.0], [-1.5, 0.0]), ("B", [8.525, 5.0], [1.5, 0.0])],
 "V5 super-circular tangential 1.3x, sep 8.45": [("B", [0.775, 5.0], [0.0, 0.388]), ("B", [9.225, 5.0], [0.0, -0.388])],
}
print("(P-0045 review candidates) init sep, min sep over T30, time of min, first t sep<6.5, end sep")
for k, parts in rev.items():
    s0, smin, tmin, tc, send = run45(parts)
    print(f"  {k:44s} init={s0:.3f} min={smin:.3f} at t={tmin:.2f} first<6.5 at t={tc} end={send:.3f}")

# (b) staggered fast-pair controls (P-0036 law, T=4)
print("(staggered speed controls, P-0036 law min sep over T4)")
for name, parts in {
  "BC staggered v1.5 (B y=4, C y=6)": [("B", [2.0, 4.0], [1.5, 0.0]), ("C", [8.0, 6.0], [-1.5, 0.0])],
  "AC staggered v1.5 (A y=4, C y=6)": [("A", [2.0, 4.0], [1.5, 0.0]), ("C", [8.0, 6.0], [-1.5, 0.0])],
  "BC staggered at rest": [("B", [2.0, 4.0], [0.0, 0.0]), ("C", [8.0, 6.0], [0.0, 0.0])],
}.items():
    print(f"  {name:36s} init sep={math.dist(parts[0][1], parts[1][1]):.3f} min T4 = {p36_minsep(parts, 4.0):.3f}")
print("(far-C range, A-B sep 2 centred at (cx,5), C at (cx-d,5), P-0036 not used here; geometry only)")
for d, cx in [(4.8, 5.0), (5.3, 5.6)]:
    print(f"  d={d}: centre x={cx}, C x={cx-d:.2f}, A=({cx-0.7071:.4f},{5-0.7071:.4f}), B=({cx+0.7071:.4f},{5+0.7071:.4f})")
