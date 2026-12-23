"""Design tonight's grant candidate: four moving pairs at separation 0.9, mixed species.
Compares the unscaled P-0036 pair law with the H-sr-scale law s(r)=0.39+0.30r (fit to 2-body rest runs).
Usage: python3 -I design_grant_2026-12-23.py <repo_root>
Reads the stdlib integrator from labs/lab-c/analysis (read-only)."""
import importlib.util, json, math, os, sys

root = sys.argv[1]
spec = importlib.util.spec_from_file_location(
    "scorer", os.path.join(root, "labs/lab-c/analysis/score_r3_2026-12-22.py"))
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
K0 = S.K

def s_lin(r):
    return 0.39 + 0.30 * r

def make_K(scaled):
    if not scaled:
        return K0
    return lambda r: s_lin(r) * K0(r)

def run(setup, scaled, T, dt_sample, h=0.002):
    S.K = make_K(scaled)
    sp = [p["species"] for p in setup["particles"]]
    pos = [list(p["pos"]) for p in setup["particles"]]
    vel = [list(p["vel"]) for p in setup["particles"]]
    out = [(0.0, [list(p) for p in pos])]
    t, nexts = 0.0, dt_sample
    while t < T - 1e-12:
        hh = min(h, T - t)
        pos, vel = S.step(pos, vel, hh, sp)
        t += hh
        if t >= nexts - 1e-12:
            out.append((t, [list(p) for p in pos])); nexts += dt_sample
    S.K = K0
    return out

def pair_seps(frames):
    return [(t, math.dist(p[0], p[1])) for t, p in frames]

def setup_candidate(sep=0.9, speed=0.1):
    # four pairs, centres at the quadrant points (5 units apart), each pair moves as a unit
    centres = [(2.5, 2.5), (7.5, 2.5), (2.5, 7.5), (7.5, 7.5)]
    pair_species = [("A", "C"), ("B", "C"), ("A", "C"), ("B", "C")]
    dirs = [(1, 0.4), (-0.6, 1), (0.8, -0.8), (-1, -0.5)]
    parts = []
    for (cx, cy), (s1, s2), (dx, dy) in zip(centres, pair_species, dirs):
        n = math.hypot(dx, dy); vx, vy = speed * dx / n, speed * dy / n
        parts.append({"species": s1, "pos": [round(cx - sep / 2, 4), round(cy, 4)], "vel": [round(vx, 4), round(vy, 4)]})
        parts.append({"species": s2, "pos": [round(cx + sep / 2, 4), round(cy, 4)], "vel": [round(vx, 4), round(vy, 4)]})
    return {"particles": parts, "duration": 1.5, "sample_dt": 0.02}

def rmse_L(a, b, tmax):
    acc, n = 0.0, 0
    for (t, pa), (_, pb) in zip(a, b):
        if t > tmax + 1e-9: break
        for x, y in zip(pa, pb):
            acc += (x[0] - y[0]) ** 2 + (x[1] - y[1]) ** 2; n += 1
    return math.sqrt(acc / (2 * n)) / 10.0 if n else float("nan")

if __name__ == "__main__":
    su = setup_candidate()
    unscaled = run(su, False, su["duration"], su["sample_dt"])
    scaled = run(su, True, su["duration"], su["sample_dt"])
    print("setup:", json.dumps(su))
    print("min pair separations (unscaled / scaled) over T:")
    for k in range(0, len(unscaled), 10):
        t, pu = unscaled[k]; _, ps = scaled[k]
        seps_u = [math.dist(pu[2*i], pu[2*i+1]) for i in range(4)]
        seps_s = [math.dist(ps[2*i], ps[2*i+1]) for i in range(4)]
        print(f"t={t:.2f} u={[round(x,3) for x in seps_u]} s={[round(x,3) for x in seps_s]}")
    for tmax in (0.5, 1.0, 1.5):
        print(f"t<={tmax}: RMSE/L scaled-vs-unscaled difference = {rmse_L(unscaled, scaled, tmax):.4f}")
