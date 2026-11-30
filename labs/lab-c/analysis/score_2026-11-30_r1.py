# Pre-registered scorer for 2026-11-30/r1/lab-c/001-008 (rules from NOTEBOOK, written before reading).
# separation = |x_particle1 - x_particle0| at common sample times.
import json, sys, math
from pathlib import Path

ROOT = Path(sys.argv[1])
def load(n):
    d = json.loads((ROOT / f"results/2026-11-30/r1/lab-c/{n:03d}.json").read_text())
    out = {}
    for s in d["samples"]:
        p = {q["id"]: q["pos"] for q in s["particles"]}
        out[round(s["t"], 6)] = abs(p[1][0] - p[0][0])
    return d, out

def diff_series(runs):
    ts = sorted(set.intersection(*[set(r.keys()) for r in runs]))
    worst = {}
    for t in ts:
        vals = [r[t] for r in runs]
        worst[t] = max(vals) - min(vals)
    return worst

groups = {"dt0045": [1, 2, 3, 4], "dt003": [5, 6, 7, 8]}
data = {}
for g, ids in groups.items():
    data[g] = {}
    for n in ids:
        d, s = load(n)
        data[g][n] = s
        print(f"{n:03d} cost={d['cost']} budget_remaining={d['budget_remaining']} n_samples={len(s)} status_events={len(d.get('events', []))}")

def pair_check(g):
    runs = list(data[g].values())
    worst = diff_series(runs)
    mx_all = max(worst.values())
    late = [v for t, v in worst.items() if t >= 1.5]
    mx_late = max(late) if late else float("nan")
    return mx_all, mx_late, worst

for g in groups:
    mx_all, mx_late, _ = pair_check(g)
    print(f"{g}: max spread over t<=2.5 = {mx_all:.3f}; max spread at t>=1.5 = {mx_late:.3f}")

# P1: dt0045 group max pairwise diff <= 0.5 over all t <= 2.5
p1_all, p1_late, _ = pair_check("dt0045")
print("P1 (dt0045 max spread <= 0.5):", "HELD" if p1_all <= 0.5 else "NOT HELD", f"({p1_all:.3f})")
print("P1 falsifier (spread > 1.0 at t>=1.5):", "TRIGGERED" if p1_late > 1.0 else "not triggered", f"({p1_late:.3f})")
# P2: dt003 control <= 0.5
p2_all, _, _ = pair_check("dt003")
print("P2 (dt003 max spread <= 0.5):", "HELD" if p2_all <= 0.5 else "NOT HELD", f"({p2_all:.3f})")
# P3: mean dt0045 separation at t=2.5 in [3.6, 4.5]
t_end = 2.5
vals = []
for n, s in data["dt0045"].items():
    key = min(s.keys(), key=lambda t: abs(t - t_end))
    vals.append(s[key])
mean_end = sum(vals) / len(vals)
print(f"P3 mean dt0045 separation near t=2.5 = {mean_end:.3f} (values {[round(v,3) for v in vals]}); band [3.6,4.5]:", "HELD" if 3.6 <= mean_end <= 4.5 else "NOT HELD")
# Min separation over each run (contact check)
for g in groups:
    for n, s in data[g].items():
        print(f"{n:03d} min sep = {min(s.values()):.3f}, max sep = {max(s.values()):.3f}")
