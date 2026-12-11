"""Seeded search for mixed crowd layouts whose lawlib prediction keeps min separation >= 2.5 (no contact).
Run: python3 -I search_crowd_2026-12-11.py <repo_root>
"""
import sys, os, math, random, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lawlib

def minsep(pos, vel, sp, T, dt=0.25):
    times = [round(i * dt, 9) for i in range(int(round(T / dt)) + 1)]
    pred = lawlib.simulate(pos, vel, sp, times, H=0.01)
    return min(math.dist(a, b) for s in pred for i, a in enumerate(s) for b in s[i + 1:])

def search(species, T, seed, tries=60, vmax=0.25, dmin=2.5):
    rng = random.Random(seed)
    n = len(species)
    best = None
    for _ in range(tries):
        pos = []
        while len(pos) < n:
            p = [rng.uniform(1.0, 9.0), rng.uniform(1.0, 9.0)]
            if all(math.dist(p, q) >= dmin for q in pos):
                pos.append(p)
        vel = [[rng.uniform(-vmax, vmax), rng.uniform(-vmax, vmax)] for _ in range(n)]
        m = minsep(pos, vel, species, T)
        if best is None or m > best[0]:
            best = (m, pos, vel)
        if m >= dmin:
            return best
    return best

if __name__ == "__main__":
    out = {}
    for name, sp, T, seed in [
        ("crowd4", ["A", "B", "C", "B"], 20.0, 11),
        ("crowd8a", ["A", "B", "C", "A", "B", "C", "A", "B"], 20.0, 12),
        ("crowd8b", ["C", "A", "B", "B", "A", "C", "A", "B"], 30.0, 13),
        ("crowd3", ["A", "B", "C"], 30.0, 14),
    ]:
        m, pos, vel = search(sp, T, seed)
        out[name] = {"species": sp, "pos": [[round(x, 4) for x in p] for p in pos],
                     "vel": [[round(x, 4) for x in v] for v in vel], "T": T, "pred_minsep_search": round(m, 3)}
        print(name, "pred min sep %.3f" % m)
    print(json.dumps(out))
