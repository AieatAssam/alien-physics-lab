"""Score lab-c round-2 replicate test (2026-11-29/r2/lab-c/001-005), written BEFORE reading
the round-2 results, using the pre-registered rules in the lab-c notebook (round 2).

Identical-input groups (checked in code, not assumed):
- dt 0.0045 group (six runs): 2026-11-28/r3/lab-c/003, 2026-11-28/r3/lab-c/004,
  2026-11-29/r1/lab-c/009, 2026-11-29/r2/lab-c/001, 002, 003.
  * Prediction (H-replicate-dt0045): at least one pair among the new runs 001-003 has
    max |separation difference| > 1.0 at some t >= 1.5.
  * Falsifier of non-reproducibility: all six runs agree pairwise within 0.5 for t >= 1.5.
- dt 0.003 group (four runs): 2026-11-28/r3/lab-c/001, 2026-11-29/r1/lab-c/001,
  2026-11-29/r2/lab-c/004, 005.
  * Prediction (H-replicate-dt003): every pair agrees within 1.0 for all t >= 1.0.
  * Falsifier: any pair differs by more than 1.0 at some t >= 1.0.

Method: pair separation per tracker sample. Pairwise comparison at the sample times of the
first run in each pair, with the other run linearly interpolated onto them. Restricted to
the common time span. Secondary: per-particle position max difference, reported for
information only (not a pre-registered rule).

Usage: python3 -I score_r2_2026-11-29.py <repo_root>
"""
import json
import math
import sys
from pathlib import Path
from itertools import combinations

root = Path(sys.argv[1])

DT0045 = [
    ("2026-11-28", "r3", "003"),
    ("2026-11-28", "r3", "004"),
    ("2026-11-29", "r1", "009"),
    ("2026-11-29", "r2", "001"),
    ("2026-11-29", "r2", "002"),
    ("2026-11-29", "r2", "003"),
]
DT003 = [
    ("2026-11-28", "r3", "001"),
    ("2026-11-29", "r1", "001"),
    ("2026-11-29", "r2", "004"),
    ("2026-11-29", "r2", "005"),
]
NEW_DT0045 = {("2026-11-29", "r2", "001"), ("2026-11-29", "r2", "002"), ("2026-11-29", "r2", "003")}


def load(day, rnd, rid):
    res = json.loads((root / "results" / day / rnd / "lab-c" / f"{rid}.json").read_text())
    req = json.loads((root / "requests" / day / rnd / "lab-c" / f"{rid}.json").read_text())
    return res, req


def setup_key(req):
    s = req["setup"]
    return (
        tuple(tuple(p["pos"]) for p in s["particles"]),
        tuple(tuple(p["vel"]) for p in s["particles"]),
        tuple(p["species"] for p in s["particles"]),
        s["duration"],
        s["sample_dt"],
    )


def series(res):
    ts, seps, pos = [], [], []
    for s in res["samples"]:
        p = s["particles"]
        ts.append(s["t"])
        seps.append(math.hypot(p[0]["pos"][0] - p[1]["pos"][0], p[0]["pos"][1] - p[1]["pos"][1]))
        pos.append([tuple(q["pos"]) for q in p])
    return ts, seps, pos


def interp(ts, vals, t):
    if t <= ts[0]:
        return vals[0]
    if t >= ts[-1]:
        return vals[-1]
    lo, hi = 0, len(ts) - 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if ts[mid] <= t:
            lo = mid
        else:
            hi = mid
    f = (t - ts[lo]) / (ts[hi] - ts[lo])
    return vals[lo] + f * (vals[hi] - vals[lo])


def interp_pos(ts, pos, t):
    out = []
    for k in range(len(pos[0])):
        xs = [frame[k][0] for frame in pos]
        ys = [frame[k][1] for frame in pos]
        out.append((interp(ts, xs, t), interp(ts, ys, t)))
    return out


def pair_diff(a, b, tmin):
    """Max |separation difference| and max per-particle position difference, t >= tmin."""
    ta, sa, pa = a
    tb, sb, pb = b
    t_lo = max(ta[0], tb[0])
    t_hi = min(ta[-1], tb[-1])
    max_sep = 0.0
    max_pos = 0.0
    n = 0
    for i, t in enumerate(ta):
        if t < max(tmin, t_lo) or t > t_hi:
            continue
        n += 1
        sep_b = interp(tb, sb, t)
        max_sep = max(max_sep, abs(sa[i] - sep_b))
        pb_t = interp_pos(tb, pb, t)
        for k in range(2):
            dx = pa[i][k][0] - pb_t[k][0]
            dy = pa[i][k][1] - pb_t[k][1]
            max_pos = max(max_pos, math.hypot(dx, dy))
    return max_sep, max_pos, n, (t_lo, t_hi)


def check_group(name, runs):
    data = {}
    keys = {}
    for r in runs:
        res, req = load(*r)
        data[r] = series(res)
        keys[r] = setup_key(req)
    base = keys[runs[0]]
    same = all(keys[r] == base for r in runs)
    print(f"== {name}: {len(runs)} runs, identical inputs (checked in request files): {same}")
    if not same:
        for r in runs:
            print("  ", r, keys[r])
    return data


def report(name, runs, data, tmin):
    print(f"  pairs, t >= {tmin}:")
    results = []
    for a, b in combinations(runs, 2):
        max_sep, max_pos, n, span = pair_diff(data[a], data[b], tmin)
        results.append((a, b, max_sep, max_pos))
        tag = f"{a[0][5:]}/{a[1]}/{a[2]} vs {b[0][5:]}/{b[1]}/{b[2]}"
        print(f"    {tag:40s} n={n:4d} span=({span[0]:.3f},{span[1]:.3f}) "
              f"max|dsep| {max_sep:6.3f}  max|dpos| {max_pos:6.3f}")
    return results


print("Round-2 replicate test, pre-registered rules (see notebook round 2).")
print()

g045 = check_group("dt 0.0045 group", DT0045)
res045 = report("dt0.0045", DT0045, g045, 1.5)

new_pairs = [(a, b, s) for a, b, s, _ in res045 if a in NEW_DT0045 and b in NEW_DT0045]
new_diverge = [(a, b, s) for a, b, s in new_pairs if s > 1.0]
print(f"  H-replicate-dt0045 prediction (some new pair > 1.0 at t >= 1.5): "
      f"{'HOLDS' if new_diverge else 'FAILS'}  ({len(new_diverge)}/{len(new_pairs)} new pairs > 1.0)")
all_within_05 = all(s <= 0.5 for _, _, s, _ in res045)
print(f"  non-reproducibility falsifier (all six agree within 0.5 for t >= 1.5): "
      f"{'FALSIFIES the claim' if all_within_05 else 'not met: claim survives'}")
print()

g003 = check_group("dt 0.003 group", DT003)
res003 = report("dt0.003", DT003, g003, 1.0)
any_over = [(a, b, s) for a, b, s, _ in res003 if s > 1.0]
print(f"  H-replicate-dt003 prediction (every pair within 1.0 for t >= 1.0): "
      f"{'HOLDS' if not any_over else 'FAILS'}  ({len(any_over)} pairs > 1.0)")
print()

# Secondary: separation stats for the dt 0.0045 new runs, late window, for the notebook.
print("Late separation at t in [1.5, 2.5] (for info), per run:")
for r in DT0045 + DT003:
    ts, sep, _ = g045.get(r) or g003.get(r)
    late = [s for t, s in zip(ts, sep) if t >= 1.5]
    print(f"  {r[0][5:]}/{r[1]}/{r[2]}: min {min(late):.3f}, max {max(late):.3f}, final {sep[-1]:.3f}")
