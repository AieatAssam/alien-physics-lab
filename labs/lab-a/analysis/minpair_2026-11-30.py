"""Plumbline: measured minimum pair separation vs time for the 2026-11-29 runs (r1/001-005, r3/001-005).
Reads results only. Run: python3 -I minpair_2026-11-30.py <repo_root>
"""
import json, math, sys, os
ROOT = sys.argv[1]
def load(p):
    return json.load(open(os.path.join(ROOT, p)))
for tag, ids in [("r1", range(1, 6)), ("r3", range(1, 6))]:
    for i in ids:
        res = load(f"results/2026-11-29/{tag}/lab-a/{i:03d}.json")
        req = load(f"requests/2026-11-29/{tag}/lab-a/{i:03d}.json")
        sp = "".join(p["species"] for p in req["setup"]["particles"])
        n = len(sp)
        if res.get("status") != "ok":
            print(tag, i, res.get("status")); continue
        S = res["samples"]
        mins = []
        for s in S:
            P = [p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])]
            m = min(math.dist(P[a], P[b]) for a in range(n) for b in range(a + 1, n))
            mins.append((s["t"], m))
        tmin = min(mins, key=lambda x: x[1])
        print(f"{tag}/{i:03d} {sp} T={req['setup']['duration']} n_samples={len(S)} "
              f"min_pair_overall={tmin[1]:.4f} at t={tmin[0]:.3f}; "
              f"first_t={mins[0][0]:.3f} min_pair_first={mins[0][1]:.3f}; last_t={mins[-1][0]:.3f} min_pair_last={mins[-1][1]:.3f}")
        if tag == "r3" and i in (1, 2, 5):
            # coarse profile of the min pair over time
            step = max(1, len(mins) // 10)
            print("   profile:", " ".join(f"{t:.2f}:{m:.3f}" for t, m in mins[::step]))
