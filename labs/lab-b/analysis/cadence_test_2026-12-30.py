"""Icarus (lab-b), 2026-12-30. Cadence test on the 12-29 trio.
dt 0.5 repeats (2026-12-30/r2/lab-b/009..020, n=12) vs dt 0.02 repeats (2026-12-29/r3/lab-b/001..030, n=30).
Compare group means at shared times t = 0.5k. Error unit: RMS over particles / L.
Usage: python3 -I cadence_test_2026-12-30.py <repo_root>
"""
import json, math, os, sys

L = 10.0
root = sys.argv[1]
A_IDS = [f"2026-12-29/r3/lab-b/{i:03d}" for i in range(1, 31)]
B_IDS = [f"2026-12-30/r2/lab-b/{i:03d}" for i in range(9, 21)]


def load(rid):
    res = json.load(open(os.path.join(root, "results", rid + ".json")))
    return {round(s["t"], 6): [p["pos"] for p in s["particles"]] for s in res["samples"]}


def mean_pos(runs, t):
    n = len(runs)
    k = len(runs[0][t])
    return [[sum(r[t][j][c] for r in runs) / n for c in range(2)] for j in range(k)]


def rms_dev(pts, centre):
    se = n = 0
    for run_pos in pts:
        for j, p in enumerate(run_pos):
            se += (p[0] - centre[j][0]) ** 2 + (p[1] - centre[j][1]) ** 2
            n += 1
    return math.sqrt(se / n) / L


A = [load(r) for r in A_IDS]
B = [load(r) for r in B_IDS]
times = sorted(set(A[0]) & set(B[0]))
shared = [t for t in times if abs(t * 2 - round(t * 2)) < 1e-6]  # multiples of 0.5

print("t, spread_A(dt0.02)/L, spread_B(dt0.5)/L, diff_of_means/L, SE_diff/L")
rows = []
for t in shared:
    if t > 30 + 1e-9:
        continue
    mA = mean_pos(A, t)
    mB = mean_pos(B, t)
    sA = rms_dev([[r[t][j] for j in range(len(r[t]))] for r in A], mA)
    sB = rms_dev([[r[t][j] for j in range(len(r[t]))] for r in B], mB)
    diff = rms_dev([mA], mB)  # RMS difference between means, per particle
    se = math.sqrt(sA ** 2 / len(A) + sB ** 2 / len(B))
    rows.append((t, sA, sB, diff, se))
    if t <= 2 or abs(t - round(t)) < 1e-9 and round(t) in (4, 6, 10, 15, 20, 25, 30):
        print(f"{t:5.1f}  {sA:.4f}  {sB:.4f}  {diff:.4f}  {se:.4f}")

print("\nmax over t<=2 of diff/SE:", max(d / s for t, _, _, d, s in rows if t <= 2 + 1e-9))
print("max over all t of diff/SE:", max(d / s for t, _, _, d, s in rows))
print("mean diff over t<=2:", sum(d for t, _, _, d, _ in rows if t <= 2 + 1e-9) / sum(1 for t, *_ in rows if t <= 2 + 1e-9))
