"""Score round-2 (2026-12-16) lab-a runs against the K-table pair-sum law (N-body integrator
from labs/lab-a/analysis/triple_additivity_2026-12-13.py). Run: python3 -I score_r2_2026-12-16.py"""
import importlib.util as u, math
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
s = u.spec_from_file_location("T", f"{ROOT}/labs/lab-a/analysis/triple_additivity_2026-12-13.py")
T = u.module_from_spec(s); s.loader.exec_module(T)
L = 10.0
WIN = [5, 10, 15, 20, 25, 30]

def wins(law, meas, n):
    return " ".join(f"t<={w}:{T.rmse_upto(law, meas, range(n), w):.4f}" for w in WIN if w <= max(meas))

def repeat_diff(m1, m2, n):
    """RMS difference between two repeats at matching times, per time bin."""
    out = []
    for w in [5, 10, 15, 20, 25, 30]:
        s = c = 0.0; mx = 0.0
        for t, p in m1.items():
            if t > w or t > max(m1) or t < w - 5 + 1e-9 or t not in m2: continue
            for i in range(n):
                d = math.dist(p[i], m2[t][i]); s += d * d; c += 1; mx = max(mx, d)
        if c: out.append(f"[{w-5},{w}] rms {math.sqrt(s/c):.3f} max {mx:.3f}")
    return out

def minsep_meas(meas):
    best = (1e9, None)
    for t, p in meas.items():
        for i in range(len(p)):
            for j in range(i + 1, len(p)):
                d = math.dist(p[i], p[j])
                if d < best[0]: best = (d, t)
    return best

for rid in ["2026-12-16/r2/lab-a/001", "2026-12-16/r2/lab-a/002",
            "2026-12-16/r2/lab-a/003", "2026-12-16/r2/lab-a/004",
            "2026-12-16/r2/lab-a/005", "2026-12-16/r2/lab-a/006",
            "2026-12-15/r3/lab-a/007", "2026-12-16/r1/lab-a/001", "2026-12-16/r1/lab-a/002"]:
    req, meas = T.load(rid)
    law = T.run(req)
    n = len(req["setup"]["particles"])
    sp = "".join(p["species"] for p in req["setup"]["particles"])
    print(rid, sp, "dur", req["setup"]["duration"], "dt", req["setup"]["sample_dt"],
          "minsep(meas) %.3f at t=%s" % minsep_meas(meas))
    print("  pair-sum vs measured:", wins(law, meas, n))

print("\n--- repeat differences (rms, max) in 5-unit bins ---")
for a, b in [("2026-12-16/r2/lab-a/001", "2026-12-16/r2/lab-a/002"),
             ("2026-12-16/r2/lab-a/003", "2026-12-16/r2/lab-a/004"),
             ("2026-12-16/r2/lab-a/005", "2026-12-16/r2/lab-a/006"),
             ("2026-12-16/r2/lab-a/005", "2026-12-15/r3/lab-a/007"),
             ("2026-12-16/r2/lab-a/006", "2026-12-15/r3/lab-a/007")]:
    _, m1 = T.load(a); _, m2 = T.load(b)
    n = len(m1[min(m1)])
    print(a.split("/")[-1], "vs", b, ":")
    for line in repeat_diff(m1, m2, n): print("   ", line)
