"""Pre-registered decomposition check (2027-01-01 r1 lab-c 005 and 006) against the triangle 2026-12-31/r2/lab-c/001.
Rule (notebook plan step 2): if A-C1 (005) and A-C2 (006) reproduce the triangle's A and C tracks within RMSE/L < 0.01 over t <= 1.5,
the triangle deviation is pair-level A-C coupling; otherwise a three-body term is needed.
Usage: python3 -I score_decomp_2027-01-01.py <repo_root>
"""
import json, math, sys, os
root = sys.argv[1]
L = 10.0
def load(p): return json.load(open(os.path.join(root, p)))
tri = load("results/2026-12-31/r2/lab-c/001.json")["samples"]
def track(samples, idx, tmax):
    return {round(s["t"], 6): s["particles"][idx]["pos"] for s in samples if s["t"] <= tmax + 1e-9}
def rmse(a_samples, a_idx, b_samples, b_idx, tmax=1.5):
    A = track(a_samples, a_idx, tmax); B = track(b_samples, b_idx, tmax)
    se = cnt = 0; mx = 0.0
    for t in A:
        if t in B:
            dx = A[t][0] - B[t][0]; dy = A[t][1] - B[t][1]
            se += dx*dx + dy*dy; cnt += 2; mx = max(mx, math.hypot(dx, dy))
    return round(math.sqrt(se/cnt)/L, 4), round(mx, 3), len(A)
r005 = load("results/2027-01-01/r1/lab-c/005.json")["samples"]
r006 = load("results/2027-01-01/r1/lab-c/006.json")["samples"]
print("triangle particles: 0=A 1=C1 2=C2 (verify species in request 2026-12-31/r2/lab-c/001)")
print("005 (A+C1) A  vs triangle A :", rmse(r005, 0, tri, 0))
print("005 (A+C1) C1 vs triangle C1:", rmse(r005, 1, tri, 1))
print("006 (A+C2) A  vs triangle A :", rmse(r006, 0, tri, 0))
print("006 (A+C2) C2 vs triangle C2:", rmse(r006, 1, tri, 2))
