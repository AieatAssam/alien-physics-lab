"""Score lab-c round-3 window tests (2026-11-28/r3/lab-c/001-008) with the
pre-registered round-3 rules from NOTEBOOK (round 3, written before results).

Rules (fixed in advance, not changed after reading results):
- Observable: pair separation per tracker sample.
- t_c = time of the first sample with separation < 0.2 (contact).
- s05 = separation at t_c + 0.5, linear interpolation between bracketing samples.
- speed = least-squares slope of separation over [t_c + 0.1, t_c + 0.4].
- Verdict on s05: ejected if > 3, bound if < 1.5, intermediate otherwise.
- Replicate rule: within a pair, |s05_a - s05_b| > 0.3 counts as not replicated.

Usage: python3 -I score_r3_2026-11-29.py <repo_root>
"""
import json
import math
import sys
from pathlib import Path

root = Path(sys.argv[1])
res_dir = root / "results" / "2026-11-28" / "r3" / "lab-c"
req_dir = root / "requests" / "2026-11-28" / "r3" / "lab-c"


def separations(result):
    out = []
    for s in result["samples"]:
        p = s["particles"]
        dx = p[0]["pos"][0] - p[1]["pos"][0]
        dy = p[0]["pos"][1] - p[1]["pos"][1]
        out.append((s["t"], math.hypot(dx, dy)))
    return out


def contact_time(seps):
    for i, (t, r) in enumerate(seps):
        if r < 0.2:
            if i == 0:
                return t
            t0, r0 = seps[i - 1]
            # linear interpolation of the crossing of 0.2
            f = (r0 - 0.2) / (r0 - r)
            return t0 + f * (t - t0)
    return None


def sep_at(seps, t_query):
    for (ta, ra), (tb, rb) in zip(seps, seps[1:]):
        if ta <= t_query <= tb:
            f = (t_query - ta) / (tb - ta) if tb > ta else 0.0
            return ra + f * (rb - ra)
    return None


def slope(seps, t_lo, t_hi):
    pts = [(t, r) for t, r in seps if t_lo <= t <= t_hi]
    if len(pts) < 2:
        return None
    n = len(pts)
    mt = sum(t for t, _ in pts) / n
    mr = sum(r for _, r in pts) / n
    num = sum((t - mt) * (r - mr) for t, r in pts)
    den = sum((t - mt) ** 2 for t, _ in pts)
    return num / den


def verdict(s05):
    if s05 > 3:
        return "ejected"
    if s05 < 1.5:
        return "bound"
    return "intermediate"


rows = []
for n in range(1, 9):
    rid = f"{n:03d}"
    res = json.loads((res_dir / f"{rid}.json").read_text())
    req = json.loads((req_dir / f"{rid}.json").read_text())
    setup = req["setup"]
    seps = separations(res)
    tc = contact_time(seps)
    s05 = sep_at(seps, tc + 0.5) if tc is not None else None
    sp = slope(seps, tc + 0.1, tc + 0.4) if tc is not None else None
    last_t, last_r = seps[-1]
    rows.append({
        "run": rid,
        "r0": math.hypot(
            setup["particles"][0]["pos"][0] - setup["particles"][1]["pos"][0],
            setup["particles"][0]["pos"][1] - setup["particles"][1]["pos"][1]),
        "dt": setup["sample_dt"],
        "T": setup["duration"],
        "n_samples": len(seps),
        "t_c": tc,
        "s05": s05,
        "speed": sp,
        "last_t": last_t,
        "last_sep": last_r,
        "verdict": verdict(s05) if s05 is not None else "no contact",
        "cost": res["cost"],
        "budget_remaining": res["budget_remaining"],
    })

print(f"{'run':>4} {'r0':>5} {'dt':>7} {'T':>4} {'n':>4} {'t_c':>7} {'s05':>7} "
      f"{'speed':>7} {'last_t':>7} {'last_sep':>9} verdict")
for r in rows:
    print(f"{r['run']:>4} {r['r0']:5.2f} {r['dt']:7.4f} {r['T']:4.1f} {r['n_samples']:4d} "
          f"{r['t_c']:7.3f} {r['s05']:7.3f} {r['speed']:7.2f} {r['last_t']:7.3f} "
          f"{r['last_sep']:9.3f} {r['verdict']}")

print()
print("Replicate check (within pair, |s05 diff| > 0.3 = not replicated):")
for a, b in [("001", "002"), ("003", "004"), ("005", "006"), ("007", "008")]:
    ra = next(r for r in rows if r["run"] == a)
    rb = next(r for r in rows if r["run"] == b)
    d = abs(ra["s05"] - rb["s05"])
    status = "replicated" if d <= 0.3 else "NOT replicated"
    print(f"  {a}/{b} dt {ra['dt']}: s05 {ra['s05']:.3f} vs {rb['s05']:.3f}, "
          f"diff {d:.3f} -> {status}; verdicts {ra['verdict']} / {rb['verdict']}")
