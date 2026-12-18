"""Matched-separation in/out radial speed for 2026-12-18 r2 001-004 (stdlib only).

Usage: python3 -I inout_speed_2026-12-18_r2.py <repo_root>
Radial speed d(sep)/dt from a local linear fit over +/-0.15 time units.
Bins sep; for each bin reports mean incoming speed (sep decreasing) and
mean outgoing speed (sep increasing), before and after the minimum-separation time.
Time-reversal (conservative, no energy change) predicts in == out in each bin.
"""
import json
import math
import os
import sys

repo = sys.argv[1]
base = os.path.join(repo, "results", "2026-12-18", "r2", "lab-c")
bins = [(1.0, 1.5), (1.5, 2.0), (2.0, 2.5), (2.5, 3.0), (3.0, 3.5), (3.5, 4.0)]


def series(i):
    with open(os.path.join(base, i + ".json")) as f:
        res = json.load(f)
    out = []
    for s in res["samples"]:
        p = s["particles"]
        dx = p[1]["pos"][0] - p[0]["pos"][0]
        dy = p[1]["pos"][1] - p[0]["pos"][1]
        out.append((s["t"], math.hypot(dx, dy)))
    return out


def radial_speed(ser, half=0.15):
    res = []
    n = len(ser)
    for k in range(n):
        t0 = ser[k][0]
        idx = [j for j in range(n) if abs(ser[j][0] - t0) <= half + 1e-12]
        ts = [ser[j][0] for j in idx]
        ds = [ser[j][1] for j in idx]
        tm = sum(ts) / len(ts)
        dm = sum(ds) / len(ds)
        den = sum((t - tm) ** 2 for t in ts)
        slope = sum((t - tm) * (d - dm) for t, d in zip(ts, ds)) / den if den > 0 else 0.0
        res.append((t0, ser[k][1], slope))
    return res


for i in ["001", "002", "003", "004"]:
    rs = radial_speed(series(i))
    tmin = min(rs, key=lambda x: x[1])[0]
    print(f"== {i}  (time of minimum separation {tmin:.2f})")
    print("  sep-bin      in_speed(n)      out_speed(n)   ratio out/in")
    for lo, hi in bins:
        inc = [-s for t, d, s in rs if lo <= d < hi and t < tmin and s < 0]
        out = [s for t, d, s in rs if lo <= d < hi and t > tmin and s > 0]
        mi = sum(inc) / len(inc) if inc else float("nan")
        mo = sum(out) / len(out) if out else float("nan")
        ratio = mo / mi if (inc and out and mi > 0) else float("nan")
        print(f"  [{lo:.1f},{hi:.1f})   {mi:6.2f} ({len(inc):3d})   {mo:6.2f} ({len(out):3d})     {ratio:5.2f}")
    print()
