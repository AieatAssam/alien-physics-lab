"""Does sample_dt change the pre-contact dynamics at identical r0 = 2.25?
Uses existing results only (no credits). Compares separation at common sample
times (multiples of 0.009 = lcm of 0.003 and 0.0045) for t < 0.6 (well before contact ~0.78).
Usage: python3 -I cross_dt_precontact_2026-11-29.py <repo_root>
"""
import json, math, sys
from pathlib import Path
root = Path(sys.argv[1])

def load(day, rnd, rid):
    return json.loads((root / "results" / day / rnd / "lab-c" / f"{rid}.json").read_text())

def seps(res):
    out = {}
    for s in res["samples"]:
        p = s["particles"]
        out[round(s["t"], 6)] = math.hypot(p[0]["pos"][0]-p[1]["pos"][0], p[0]["pos"][1]-p[1]["pos"][1])
    return out

def at(d, t):
    for k in d:
        if abs(k - t) < 1e-6:
            return d[k]
    return None

runs = {
    "r3-001 dt.003 (2026-11-28)": seps(load("2026-11-28", "r3", "001")),
    "r3-003 dt.0045 (2026-11-28)": seps(load("2026-11-28", "r3", "003")),
    "r1-001 dt.003 (2026-11-29)": seps(load("2026-11-29", "r1", "001")),
    "r1-009 dt.0045 (2026-11-29)": seps(load("2026-11-29", "r1", "009")),
}
common = [round(0.009 * m, 6) for m in range(1, 70)]  # t up to 0.621
print("t, sep per run (common sample times, t <= 0.621)")
names = list(runs)
diffs = {}
for t in common:
    vals = [at(runs[n], t) for n in names]
    if any(v is None for v in vals):
        continue
    print(f"{t:6.3f} " + " ".join(f"{v:7.4f}" for v in vals))
print()
# Pairwise: max abs diff over common pre-contact times, and RMS
import itertools
for a, b in itertools.combinations(names, 2):
    dd = []
    for t in common:
        va, vb = at(runs[a], t), at(runs[b], t)
        if va is not None and vb is not None:
            dd.append(va - vb)
    if dd:
        rms = math.sqrt(sum(x*x for x in dd)/len(dd))
        print(f"{a} vs {b}: n={len(dd)}, mean diff {sum(dd)/len(dd):+.4f}, rms {rms:.4f}, max|d| {max(abs(x) for x in dd):.4f}")
