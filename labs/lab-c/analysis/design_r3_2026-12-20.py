"""Round-3 design search (lab-c). Usage: python3 -I design_r3_2026-12-20.py <repo_root>
Uses the pair-summed law (P-0036 form) from labs/lab-c/analysis/nbody_pairlaw_stdlib.py.
Finds layouts that (a) stay clear of contact under the law (min pred sep >= MINSEP) and
(b) reach predicted separations >= 9 (far-field K clamp region) where possible."""
import math, random, sys, json
root = sys.argv[1]
src = open(f"{root}/labs/lab-c/analysis/nbody_pairlaw_stdlib.py").read().replace("\nmain()", "")
ns = {}; exec(compile(src, "nb", "exec"), ns)
simulate = ns["simulate"]
random.seed(7)
def run(parts, T, dt, h=0.005):
    traj = simulate(parts, T, dt, h=h)
    mins = 1e9; maxs = 0.0
    for pos in traj:
        for a in range(len(pos)):
            for b in range(a + 1, len(pos)):
                d = math.dist(pos[a], pos[b]); mins = min(mins, d); maxs = max(maxs, d)
    inside = all(0.0 <= c <= 10.0 for pos in traj for p in pos for c in p)
    return mins, maxs, traj
def search(species, n_trials, T, sep_lo, sep_hi, minsep, speed, want_max):
    best = None
    for _ in range(n_trials):
        parts = []
        ok = True
        for i, sp in enumerate(species):
            if i == 0:
                pos = [random.uniform(1.5, 8.5), random.uniform(1.5, 8.5)]
            else:
                ang = random.uniform(0, 2 * math.pi); d = random.uniform(sep_lo, sep_hi)
                pos = [parts[0]["pos"][0] + d * math.cos(ang), parts[0]["pos"][1] + d * math.sin(ang)]
                if not (0.5 <= pos[0] <= 9.5 and 0.5 <= pos[1] <= 9.5): ok = False; break
            ang = random.uniform(0, 2 * math.pi)
            vel = [speed * math.cos(ang), speed * math.sin(ang)]
            parts.append({"species": sp, "pos": [round(pos[0], 4), round(pos[1], 4)], "vel": [round(vel[0], 4), round(vel[1], 4)]})
        if not ok: continue
        mins, maxs, _ = run(parts, T, 0.02)
        if mins < minsep: continue
        score = maxs if want_max else -maxs
        if best is None or score > best[0]:
            best = (score, mins, maxs, parts)
    return best
print("2-body A-B, start 6-7, T 20, need min>=3:")
b1 = search(["A", "B"], 400, 20, 6.0, 7.0, 3.0, 0.4, True)
print(" best", b1 and (round(b1[1], 3), round(b1[2], 3), b1[3]))
print("2-body B-C (repulsive), start 5-6, T 20, need min>=3:")
b2 = search(["B", "C"], 400, 20, 5.0, 6.0, 3.0, 0.4, True)
print(" best", b2 and (round(b2[1], 3), round(b2[2], 3), b2[3]))
print("3-body A,B,C, T 30, start within 3-5 of seed, need min>=3:")
b3 = search(["A", "B", "C"], 400, 30, 3.0, 5.0, 3.0, 0.4, False)
print(" best", b3 and (round(b3[1], 3), round(b3[2], 3), b3[3]))
json.dump({"AB": b1 and b1[3], "BC": b2 and b2[3], "ABC": b3 and b3[3]}, open(f"{root}/out/labs/lab-c/analysis/design_r3_2026-12-20.json", "w"), indent=1)
