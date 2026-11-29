"""Late-time reproducibility at identical setups (existing results only).
Same dt => same sample times. Reports separation at common times t >= 1.0 for
identical-start runs: r0 2.25 dt 0.003 (r3-001, r1-001) and dt 0.0045 (r3-003, r3-004, r1-009).
Usage: python3 -I late_replicates_2026-11-29.py <repo_root>
"""
import json, math, sys
from pathlib import Path
root = Path(sys.argv[1])

def seps(day, rnd, rid):
    res = json.loads((root / "results" / day / rnd / "lab-c" / f"{rid}.json").read_text())
    out = {}
    for s in res["samples"]:
        p = s["particles"]
        out[round(s["t"], 6)] = math.hypot(p[0]["pos"][0]-p[1]["pos"][0], p[0]["pos"][1]-p[1]["pos"][1])
    return out

sets = {
    "dt0.003": [("2026-11-28", "r3", "001"), ("2026-11-29", "r1", "001")],
    "dt0.0045": [("2026-11-28", "r3", "003"), ("2026-11-28", "r3", "004"), ("2026-11-29", "r1", "009")],
}
for label, ids in sets.items():
    data = [seps(*i) for i in ids]
    names = [f"{day[5:]}/{rnd}/{rid}" for (day, rnd, rid) in ids]
    print(f"== {label}")
    common = sorted(set.intersection(*[set(d) for d in data]))
    late = [t for t in common if t >= 1.0]
    print("  t      " + "  ".join(f"{n:>16}" for n in names))
    for t in late[::max(1, len(late)//12)]:
        print(f"  {t:6.3f} " + "  ".join(f"{d[t]:16.4f}" for d in data))
    for i in range(len(data)):
        for j in range(i+1, len(data)):
            dd = [abs(data[i][t]-data[j][t]) for t in late]
            print(f"  {names[i]} vs {names[j]}: max|d| t>=1 {max(dd):.3f}, t>=1.5 {max(abs(data[i][t]-data[j][t]) for t in late if t>=1.5):.3f}")
