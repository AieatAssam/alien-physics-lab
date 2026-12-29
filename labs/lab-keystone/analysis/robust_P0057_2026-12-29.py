"""Local robustness check of P-0057 predict() on random in-domain setups (no experiment cost).
In domain: species A/B/C, N in 1..4, every pair distance in [3.5, 9], any velocity, duration <= 30.
Checks: no exception, finite outputs, correct sample count, particles stay in [0,10].
Run: python3 -B -I robust_P0057_2026-12-29.py
"""
import importlib.util, math, random
REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p57", REPO + "/papers/P-0057/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(20261229)
fails, n_ok, worst_wall = [], 0, 0.0
def sample_setup(N):
    while True:
        ps = []
        for _ in range(N):
            ps.append({"species": rng.choice("ABC"), "pos": [rng.uniform(0.5, 9.5), rng.uniform(0.5, 9.5)],
                       "vel": [rng.uniform(-1, 1), rng.uniform(-1, 1)]})
        ok = all(3.5 <= math.dist(ps[i]["pos"], ps[j]["pos"]) <= 9.0 for i in range(N) for j in range(i+1, N))
        if ok or N == 1:
            return {"particles": ps, "duration": 30.0, "sample_dt": 0.1}
for trial in range(300):
    N = rng.randint(1, 4)
    setup = sample_setup(N)
    try:
        out = m.predict(setup)
    except Exception as e:
        fails.append((trial, N, repr(e))); continue
    if len(out) != 301 or any(not math.isfinite(c) for s in out for p in s["particles"] for c in p["pos"]):
        fails.append((trial, N, "bad output")); continue
    for s in out:
        for p in s["particles"]:
            x, y = p["pos"]
            worst_wall = max(worst_wall, -min(x, y), max(x, y) - 10.0)
    n_ok += 1
print(f"ok={n_ok} failures={len(fails)} max wall excursion={worst_wall:.2e}")
for f in fails[:10]: print(f)
