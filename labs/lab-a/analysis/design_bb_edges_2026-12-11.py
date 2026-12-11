"""Design round-2 B-B runs on the edges of P-0046's domain (r0 7 to 9) and a pericentre bracket (1.5 to 1.9).
Run: python3 -I design_bb_edges_2026-12-11.py. Uses the repo scorer's law (score_generic_2026-12-10.py) to screen
configs: law min/max pair separation over T=30 and the min/max coordinate of any particle."""
import importlib.util, math
S = "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis/score_generic_2026-12-10.py"
spec = importlib.util.spec_from_file_location("sc", S); sc = importlib.util.module_from_spec(spec); spec.loader.exec_module(sc)

def cfg(r0, u, cy=5.0):
    x1 = 5.0 - r0 / 2; x2 = 5.0 + r0 / 2
    return {"setup": {"particles": [
        {"species": "B", "pos": [x1, cy], "vel": [0.0, -u]},
        {"species": "B", "pos": [x2, cy], "vel": [0.0, u]}],
        "duration": 30.0, "sample_dt": 0.05}}

def screen(label, r0, u):
    traj = sc.simulate(cfg(r0, u), False)
    seps = [math.dist(a[0], a[1]) for a in traj.values()]
    xs = [p[0] for a in traj.values() for p in a]; ys = [p[1] for a in traj.values() for p in a]
    print(f"{label:28s} r0={r0} u={u:.4f} law min sep={min(seps):.3f} max sep={max(seps):.3f} "
          f"coord range x[{min(xs):.2f},{max(xs):.2f}] y[{min(ys):.2f},{max(ys):.2f}]")

# circular speed per particle from K at r0: u^2 = 0.25 K(r) / (1.44 r^1.5)
for r0 in (7.0, 9.0):
    uc = math.sqrt(0.25 * sc.K(r0) / (1.44 * r0 ** 1.5))
    screen("circular upper/lower edge", r0, uc)
    screen("0.9x circular", r0, 0.9 * uc)
# pericentre bracket at r0=8 (geometry of round 1 001-010): search u giving law min sep 1.7 and 1.8
def minsep(u):
    traj = sc.simulate(cfg(8.0, u), False)
    return min(math.dist(a[0], a[1]) for a in traj.values())
for target in (1.7, 1.8):
    lo, hi = 0.27, 0.29  # 0.27 gives ~1.42, 0.29 gives ~2.01 (round 1)
    for _ in range(30):
        mid = 0.5 * (lo + hi)
        if minsep(mid) > target: hi = mid
        else: lo = mid
    screen(f"pericentre bracket {target}", 8.0, 0.5 * (lo + hi))
