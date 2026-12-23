"""Lab-c round 3 (2026-12-23): predicted discrimination between three pair-force variants.
  U  = unscaled P-0036 law
  L  = pre-registered linear scale s(r)=0.39+0.30r (fit on r<=1.5 only; exceeds 1 for r>2.03)
  C  = same linear scale clamped to s<=1 (added after reading the design; far-field unchanged)
Usage: python3 -I discriminate_r3_2026-12-23.py <repo_root>
Reads the scorer and integrator from labs/lab-c/analysis (read-only)."""
import importlib.util, json, math, os, sys

root = sys.argv[1]
def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, os.path.join(root, rel))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
S = load("scorer", "labs/lab-c/analysis/score_r3_2026-12-22.py")
K0 = S.K

VARIANTS = {
    "U": lambda r: K0(r),
    "L": lambda r: (0.39 + 0.30 * r) * K0(r),
    "C": lambda r: min(1.0, 0.39 + 0.30 * r) * K0(r),
}

def run(parts, duration, sample_dt, variant, h=0.002):
    S.K = VARIANTS[variant]
    sp = [p["species"] for p in parts]
    pos = [list(map(float, p["pos"])) for p in parts]
    vel = [list(map(float, p["vel"])) for p in parts]
    frames = [(0.0, [list(p) for p in pos])]
    t, nxt = 0.0, sample_dt
    while t < duration - 1e-12:
        hh = min(h, duration - t)
        pos, vel = S.step(pos, vel, hh, sp); t += hh
        if t >= nxt - 1e-12:
            frames.append((t, [list(p) for p in pos])); nxt += sample_dt
    S.K = K0
    return frames

def rmse_L(a, b, tmax):
    acc, n = 0.0, 0
    for (t, pa), (_, pb) in zip(a, b):
        if t > tmax + 1e-9: break
        for x, y in zip(pa, pb):
            acc += (x[0] - y[0]) ** 2 + (x[1] - y[1]) ** 2; n += 1
    return math.sqrt(acc / (2 * n)) / 10.0 if n else float("nan")

def report(name, setup, tmaxes):
    f = {v: run(setup["particles"], setup["duration"], setup["sample_dt"], v) for v in VARIANTS}
    print(f"== {name}")
    for tm in tmaxes:
        print(f"  t<={tm}: U-L {rmse_L(f['U'], f['L'], tm):.4f}  U-C {rmse_L(f['U'], f['C'], tm):.4f}  L-C {rmse_L(f['L'], f['C'], tm):.4f}")
    # min pair separation over run for each variant
    for v in VARIANTS:
        mins = min(math.dist(fr[1][i], fr[1][j]) for fr in f[v] for i in range(len(setup['particles'])) for j in range(i+1, len(setup['particles'])))
        print(f"  {v}: min pair sep over T {mins:.3f}")

GRANT = json.load(open(os.path.join(root, "out/requests/2026-12-23/r3/lab-c/001.json"))) if os.path.exists(os.path.join(root, "out/requests/2026-12-23/r3/lab-c/001.json")) else None

# Candidate 1: grant design, as pre-registered (8 particles, T 1.5, dt 0.02)
design = {"particles": [
 {"species":"A","pos":[2.05,2.5],"vel":[0.0928,0.0371]},{"species":"C","pos":[2.95,2.5],"vel":[0.0928,0.0371]},
 {"species":"B","pos":[7.05,2.5],"vel":[-0.0514,0.0857]},{"species":"C","pos":[7.95,2.5],"vel":[-0.0514,0.0857]},
 {"species":"A","pos":[2.05,7.5],"vel":[0.0707,-0.0707]},{"species":"C","pos":[2.95,7.5],"vel":[0.0707,-0.0707]},
 {"species":"B","pos":[7.05,7.5],"vel":[-0.0894,-0.0447]},{"species":"C","pos":[7.95,7.5],"vel":[-0.0894,-0.0447]}],
 "duration":1.5,"sample_dt":0.02}
report("grant design (8-body, T1.5)", design, (0.5, 1.0, 1.5))

# Candidate 2: A-C repulsive pair approaching head-on at 0.3 each (closest approach sensitive to short range)
approach = {"particles": [
 {"species":"A","pos":[4.5,5.0],"vel":[0.3,0.0]},{"species":"C","pos":[5.5,5.0],"vel":[-0.3,0.0]}],
 "duration":1.5,"sample_dt":0.01}
report("A-C head-on approach, sep 1.0, speed 0.3 (T1.5)", approach, (0.5, 1.0, 1.5))

# Candidate 3: A-C at rest, sep 2.5 (locates where the scale should be 1)
far = {"particles": [
 {"species":"A","pos":[3.75,5.0],"vel":[0.0,0.0]},{"species":"C","pos":[6.25,5.0],"vel":[0.0,0.0]}],
 "duration":2.0,"sample_dt":0.02}
report("A-C rest, sep 2.5 (T2)", far, (0.5, 1.0, 2.0))

# Candidate 4: B-C head-on approach, sep 1.5, speed 0.4
approach2 = {"particles": [
 {"species":"B","pos":[4.25,5.0],"vel":[0.4,0.0]},{"species":"C","pos":[5.75,5.0],"vel":[-0.4,0.0]}],
 "duration":1.5,"sample_dt":0.01}
report("B-C head-on approach, sep 1.5, speed 0.4 (T1.5)", approach2, (0.5, 1.0, 1.5))
