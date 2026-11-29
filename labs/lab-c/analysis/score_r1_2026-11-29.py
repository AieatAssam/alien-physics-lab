"""Score lab-c round-1 grid-phase test (2026-11-29/r1/lab-c/001-012).

Rules are the pre-registered ones in the lab-c notebook (2026-11-29 round 1),
unchanged:
- Observable: pair separation per tracker sample.
- t_c = first sample with separation < 0.2 (linear interpolation of the crossing).
- s05 = separation at t_c + 0.5 (linear interpolation).
- Verdict on s05: ejected if > 3, bound if < 1.5, intermediate otherwise.
- Series A (dt 0.003, k = 0..7, requests 001-008): physics-smooth reading predicts
  all ejected and no adjacent-step s05 jump above 0.3. Grid-phase reading (H-mech)
  is supported by an adjacent-step s05 jump above 0.5 or a verdict flip.
- Series B (dt 0.0045, k = 0, 2, 4, 6, requests 009-012): predicted all bound (s05 < 1.5).

Usage: python3 -I score_r1_2026-11-29.py <repo_root>
"""
import json
import math
import sys
from pathlib import Path

root = Path(sys.argv[1])
res_dir = root / "results" / "2026-11-29" / "r1" / "lab-c"
req_dir = root / "requests" / "2026-11-29" / "r1" / "lab-c"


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
            f = (r0 - 0.2) / (r0 - r)
            return t0 + f * (t - t0)
    return None


def sep_at(seps, t_query):
    for (ta, ra), (tb, rb) in zip(seps, seps[1:]):
        if ta <= t_query <= tb:
            f = (t_query - ta) / (tb - ta) if tb > ta else 0.0
            return ra + f * (rb - ra)
    return None


def verdict(s05):
    if s05 is None:
        return "no s05 (run too short or no contact)"
    if s05 > 3:
        return "ejected"
    if s05 < 1.5:
        return "bound"
    return "intermediate"


rows = []
for n in range(1, 13):
    rid = f"{n:03d}"
    res = json.loads((res_dir / f"{rid}.json").read_text())
    req = json.loads((req_dir / f"{rid}.json").read_text())
    setup = req["setup"]
    seps = separations(res)
    tc = contact_time(seps)
    s05 = sep_at(seps, tc + 0.5) if tc is not None else None
    p = setup["particles"]
    r0 = math.hypot(p[0]["pos"][0] - p[1]["pos"][0], p[0]["pos"][1] - p[1]["pos"][1])
    rows.append({
        "run": rid,
        "r0": r0,
        "dt": setup["sample_dt"],
        "T": setup["duration"],
        "n": len(seps),
        "t_c": tc,
        "s05": s05,
        "verdict": verdict(s05),
        "last_t": seps[-1][0],
        "cost": res["cost"],
        "status": res.get("status", ""),
    })

print(f"{'run':>4} {'r0':>6} {'dt':>7} {'T':>4} {'n':>5} {'t_c':>8} {'s05':>8} {'last_t':>7} verdict")
for r in rows:
    tc_s = f"{r['t_c']:8.4f}" if r["t_c"] is not None else "    none"
    s_s = f"{r['s05']:8.3f}" if r["s05"] is not None else "    none"
    print(f"{r['run']:>4} {r['r0']:6.3f} {r['dt']:7.4f} {r['T']:4.1f} {r['n']:5d} "
          f"{tc_s} {s_s} {r['last_t']:7.3f} {r['verdict']}")

print()
print("Series A (dt 0.003), adjacent-step s05 jumps (H-mech needs > 0.5 or a verdict flip):")
A = [r for r in rows if r["run"] in {f"{i:03d}" for i in range(1, 9)}]
for a, b in zip(A, A[1:]):
    if a["s05"] is None or b["s05"] is None:
        print(f"  {a['run']}->{b['run']}: missing s05")
        continue
    jump = abs(b["s05"] - a["s05"])
    flip = a["verdict"] != b["verdict"]
    print(f"  {a['run']}->{b['run']}: s05 {a['s05']:.3f} -> {b['s05']:.3f}, "
          f"|jump| {jump:.3f}, verdict {a['verdict']} -> {b['verdict']}"
          + ("  <-- H-mech signal" if (jump > 0.5 or flip) else ""))
s_all = [r["s05"] for r in A if r["s05"] is not None]
print(f"  series A range of s05: {min(s_all):.3f} .. {max(s_all):.3f}")
print(f"  series A all ejected: {all(r['verdict'] == 'ejected' for r in A)}")

print()
print("Series B (dt 0.0045), predicted all bound (s05 < 1.5):")
B = [r for r in rows if r["run"] in {"009", "010", "011", "012"}]
for r in B:
    print(f"  {r['run']} r0 {r['r0']:.3f}: s05 {r['s05']:.3f}, verdict {r['verdict']}, "
          f"last_t {r['last_t']:.3f}")
print(f"  series B all bound: {all(r['verdict'] == 'bound' for r in B)}")
