"""Icarus (lab-b) design, 2027-01-02, round 2. Seeded. Writes request JSON files.
H1 split: N=5, T 2, speed 0.3, min initial sep cells, 3 identical-input repeats each.
Crowd check: N=8, T 30, closest pair 1.14 and 1.30, all pairs in [1, 9], speeds 0.5-0.8."""
import json, math, os, random, sys

ROOT = sys.argv[1]
DATE, RND, LAB = "2027-01-02", "r2", "lab-b"
OUTDIR = os.path.join(ROOT, "requests", DATE, RND, LAB)
os.makedirs(OUTDIR, exist_ok=True)
SPECIES = "ABC"
rng = random.Random(20270102)

def seps(P):
    return [math.dist(P[i], P[j]) for i in range(len(P)) for j in range(i + 1, len(P))]

def speed_vec(s):
    th = rng.uniform(0, 2 * math.pi)
    return [round(s * math.cos(th), 3), round(s * math.sin(th), 3)]

def h1_set(lo, hi, n=5, v=0.3):
    while True:
        P = [[round(rng.uniform(1.0, 9.0), 3), round(rng.uniform(1.0, 9.0), 3)] for _ in range(n)]
        d = seps(P)
        if lo <= min(d) <= hi and max(d) <= 9.0:
            return P, [speed_vec(v) for _ in range(n)]

def crowd_set(target, n=8):
    # Fix a pair at distance `target`; place the rest at >= target+0.05 from every point
    # and <= 8.5 from every point so the closest pair is exactly `target` and all pairs <= 9.
    while True:
        a = [rng.uniform(2.0, 8.0), rng.uniform(2.0, 8.0)]
        th = rng.uniform(0, 2 * math.pi)
        b = [a[0] + target * math.cos(th), a[1] + target * math.sin(th)]
        P = [a, b]
        tries = 0
        while len(P) < n and tries < 200000:
            tries += 1
            c = [round(rng.uniform(0.5, 9.5), 3), round(rng.uniform(0.5, 9.5), 3)]
            if all(target + 0.05 <= math.dist(c, q) <= 8.5 for q in P):
                P.append(c)
        if len(P) == n:
            P = [[round(x, 3), round(y, 3)] for x, y in P]
            d = seps(P)
            assert abs(min(d) - target) < 0.01 and max(d) <= 9.0
            return P, [speed_vec(rng.uniform(0.5, 0.8)) for _ in range(n)]

reqs = []
# H1 split: 4 min-sep cells x 3 identical-input repeats, N=5, T 2, speed 0.3
cells = [("h1_sep1.0-1.5", 1.0, 1.5), ("h1_sep2.0-2.5", 2.0, 2.5), ("h1_sep3.0-3.5", 3.0, 3.5), ("h1_sep3.6-4.2", 3.6, 4.2)]
for name, lo, hi in cells:
    P, V = h1_set(lo, hi)
    for rep in range(1, 4):
        reqs.append((f"Icarus H1 split (open question 2), cell {name}: 5 mixed A/B/C, min initial sep in [{lo},{hi}], all pairs <= 9, speed 0.3, identical inputs repeat {rep}/3, T 2. Tests whether early error rises as min separation falls (H1).", P, V, 2.0))

# Crowd checks: N=8, T 30, closest pair 1.14 and 1.30
for tgt in (1.14, 1.30):
    P, V = crowd_set(tgt)
    reqs.append((f"Icarus crowd check: 8 mixed A/B/C, closest pair {tgt}, all pairs in [{tgt}, 9], speeds 0.5-0.8, T 30. In-domain test of P-0059 at exam crowd size (H1 band 1.0-1.5).", P, V, 30.0))

cost = 0.0
for i, (purpose, P, V, T) in enumerate(reqs, start=1):
    if len(P) == 5:
        species = ["A", "B", "C", "A", "B"]   # fixed species pattern for the split
    else:
        species = ["A", "B", "C", "A", "B", "C", "A", "B"]
    parts = [{"species": species[k], "pos": P[k], "vel": V[k]} for k in range(len(P))]
    rid = f"{DATE}/{RND}/{LAB}/{i:03d}"
    doc = {"request_id": rid, "lab": LAB, "account": "research", "purpose": purpose[:500],
           "setup": {"particles": parts, "duration": T, "sample_dt": 0.02},
           "instruments": ["tracker", "census"]}
    with open(os.path.join(OUTDIR, f"{i:03d}.json"), "w") as f:
        json.dump(doc, f, indent=1)
    cost += 1 + 0.02 * len(P) * T
    min_sep = min(seps(P))
    print(rid, "N=%d" % len(P), "T=%g" % T, "minsep=%.3f" % min_sep, "maxsep=%.3f" % max(seps(P)), "cost=%.2f" % (1 + 0.02 * len(P) * T))
print("total cost %.2f" % cost)
