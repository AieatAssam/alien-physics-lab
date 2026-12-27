"""Compare 2026-12-27/r2/005 with 2026-12-26/r2/002 (identical setup). Per-sample RMS difference of positions.
Tracker noise alone gives RMS difference ~ sqrt(2) * sigma per coordinate. Larger, growing differences mean the trajectories diverge.
Usage: python3 -I determinism_2026-12-27_r2_005.py <repo_root>"""
import json, math, os, sys
root = sys.argv[1]
a = json.load(open(os.path.join(root, "results/2026-12-26/r2/lab-c/002.json")))
b = json.load(open(os.path.join(root, "results/2026-12-27/r2/lab-c/005.json")))
ra = json.load(open(os.path.join(root, "requests/2026-12-26/r2/lab-c/002.json")))["setup"]
rb = json.load(open(os.path.join(root, "requests/2026-12-27/r2/lab-c/005.json")))["setup"]
print("setups equal:", ra["particles"] == rb["particles"], "| 002 dur", ra["duration"], "005 dur", rb["duration"])
bm = {round(s["t"], 6): s for s in b["samples"]}
for s in a["samples"]:
    t = round(s["t"], 6)
    if t not in bm or abs(t * 100 - round(t * 100)) > 1e-9: continue
    if round(t * 100) % 25 != 0: continue
    se = 0.0
    for p, q in zip(s["particles"], bm[t]["particles"]):
        se += (p["pos"][0]-q["pos"][0])**2 + (p["pos"][1]-q["pos"][1])**2
    print(f"t={t:.2f} rms_diff={math.sqrt(se/4):.4f}")
