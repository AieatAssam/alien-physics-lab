"""Icarus (lab-b) design, 2027-01-02, round 3. Seeded. Writes request JSON files under out/requests.
Sub-1 test of P-0059 (full-run bound 0.6): two 8-particle T30 runs with closest pair 0.6 and 0.8,
plus one 2-particle T30 run at 0.55. Total cost 5.8 + 5.8 + 2.2 = 13.8 of the 14.0 remaining.
Usage: python3 -I design_2027-01-02_r3.py <out_root>"""
import json, math, os, random, sys

ROOT = sys.argv[1]
DATE, RND, LAB = "2027-01-02", "r3", "lab-b"
OUTDIR = os.path.join(ROOT, "requests", DATE, RND, LAB)
os.makedirs(OUTDIR, exist_ok=True)
rng = random.Random(20270103)


def seps(P):
    return [math.dist(P[i], P[j]) for i in range(len(P)) for j in range(i + 1, len(P))]


def speed_vec(s):
    th = rng.uniform(0, 2 * math.pi)
    return [round(s * math.cos(th), 3), round(s * math.sin(th), 3)]


def crowd_set(target, n):
    # Fix one pair at distance `target`; every other particle is >= target+0.05 from all others
    # and <= 8.5 from all others, so the closest pair is exactly `target` and all pairs <= 9.
    while True:
        a = [rng.uniform(2.0, 8.0), rng.uniform(2.0, 8.0)]
        th = rng.uniform(0, 2 * math.pi)
        b = [a[0] + target * math.cos(th), a[1] + target * math.sin(th)]
        P = [a, b]
        tries = 0
        while len(P) < n and tries < 200000:
            tries += 1
            c = [rng.uniform(0.5, 9.5), rng.uniform(0.5, 9.5)]
            if all(target + 0.05 <= math.dist(c, q) <= 8.5 for q in P):
                P.append(c)
        if len(P) == n:
            P = [[round(x, 3), round(y, 3)] for x, y in P]
            d = seps(P)
            assert abs(min(d) - target) < 0.01 and max(d) <= 9.0, (min(d), max(d))
            return P


reqs = []
# 1) N=8, closest pair 0.6, speeds 0.5-0.8, species ABCABCAB
P = crowd_set(0.60, 8)
reqs.append(("Icarus sub-1 crowd: 8 mixed A/B/C, closest pair 0.60, all pairs <= 9, speeds 0.5-0.8, T 30. "
             "Tests whether P-0059 full-run bound 0.6 holds for 8 particles below 1.0 (open question 5 / sub-1 gap).",
             P, [speed_vec(rng.uniform(0.5, 0.8)) for _ in P], 30.0, "ABCABCAB"))
# 2) N=8, closest pair 0.8, different species order so A/B/C counts differ
P = crowd_set(0.80, 8)
reqs.append(("Icarus sub-1 crowd: 8 mixed A/B/C, closest pair 0.80, all pairs <= 9, speeds 0.5-0.8, T 30, "
             "species order CBAACBBC. Second sub-1 crowd point, different species pattern.",
             P, [speed_vec(rng.uniform(0.5, 0.8)) for _ in P], 30.0, "CBAACBBC"))
# 3) N=2, separation 0.55, speed 0.5, species A and C
P = [[4.0, 4.0], [4.55, 4.0]]
reqs.append(("Icarus sub-1 pair: 2 particles (A, C) at separation 0.55, speed 0.5 each, T 30. "
             "Lowest-N check of the sub-1 gap, near the R_FLOOR 0.5 of the P-0057 law.",
             P, [[0.5, 0.0], [-0.5, 0.0]], 30.0, "AC"))

total = 0.0
for i, (purpose, P, V, T, sp) in enumerate(reqs, start=1):
    parts = [{"species": sp[k], "pos": P[k], "vel": V[k]} for k in range(len(P))]
    rid = f"{DATE}/{RND}/{LAB}/{i:03d}"
    doc = {"request_id": rid, "lab": LAB, "account": "research", "purpose": purpose[:500],
           "setup": {"particles": parts, "duration": T, "sample_dt": 0.02},
           "instruments": ["tracker", "census"]}
    with open(os.path.join(OUTDIR, f"{i:03d}.json"), "w") as f:
        json.dump(doc, f, indent=1)
    cost = 1 + 0.02 * len(P) * T
    total += cost
    print(rid, "N=%d" % len(P), "T=%g" % T, "minsep=%.3f" % min(seps(P)),
          "maxsep=%.3f" % max(seps(P)), "cost=%.2f" % cost)
print("total cost %.2f" % total)
