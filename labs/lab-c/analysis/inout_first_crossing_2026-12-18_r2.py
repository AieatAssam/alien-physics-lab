"""First-encounter matched-separation speeds, 2026-12-18 r2 001-004 (stdlib only).

Usage: python3 -I inout_first_crossing_2026-12-18_r2.py <repo_root>
t_c = first time sep < 0.5 (first contact). For each separation bin:
  in  = mean radial speed over the first contiguous run with sep in bin, t < t_c
  out = mean radial speed over the first contiguous run with sep in bin, t > t_c
        and only if that run is separating (speed > 0); else 'none'.
Conservative (time-reversible) dynamics predicts out == in per bin.
"""
import json
import math
import os
import sys

repo = sys.argv[1]
base = os.path.join(repo, "results", "2026-12-18", "r2", "lab-c")
bins = [(1.0, 1.5), (1.5, 2.0), (2.0, 2.5), (2.5, 3.0), (3.0, 3.5), (3.5, 4.0)]


def load(i):
    with open(os.path.join(base, i + ".json")) as f:
        res = json.load(f)
    ser = []
    for s in res["samples"]:
        p = s["particles"]
        dx = p[1]["pos"][0] - p[0]["pos"][0]
        dy = p[1]["pos"][1] - p[0]["pos"][1]
        ser.append((s["t"], math.hypot(dx, dy)))
    return ser


def radial(ser, half=0.15):
    n = len(ser)
    out = []
    for k in range(n):
        t0 = ser[k][0]
        idx = [j for j in range(n) if abs(ser[j][0] - t0) <= half + 1e-12]
        ts = [ser[j][0] for j in idx]
        ds = [ser[j][1] for j in idx]
        tm = sum(ts) / len(ts)
        dm = sum(ds) / len(ds)
        den = sum((t - tm) ** 2 for t in ts)
        slope = sum((t - tm) * (d - dm) for t, d in zip(ts, ds)) / den
        out.append(slope)
    return out


def first_run(ser, rs, lo, hi, idxs):
    run = []
    started = False
    for k in idxs:
        if lo <= ser[k][1] < hi:
            run.append(k)
            started = True
        elif started:
            break
    return run


for i in ["001", "002", "003", "004"]:
    ser = load(i)
    rs = radial(ser)
    tc = next(t for t, d in ser if d < 0.5)
    k_c = next(k for k, (t, d) in enumerate(ser) if d < 0.5)
    pre = list(range(0, k_c))
    post = list(range(k_c, len(ser)))
    print(f"== {i}  first contact t={tc:.2f}")
    print("  sep-bin     in_speed  out_speed  out/in   (run lengths in/out in samples)")
    for lo, hi in bins:
        rin = first_run(ser, rs, lo, hi, pre)
        rout = first_run(ser, rs, lo, hi, post)
        si = [rs[k] for k in rin]
        so = [rs[k] for k in rout]
        mi = -sum(si) / len(si) if si else float("nan")
        mo = sum(so) / len(so) if so else float("nan")
        if so and mo > 0:
            ratio = mo / mi if mi > 0 else float("nan")
            print(f"  [{lo:.1f},{hi:.1f})  {mi:8.2f}  {mo:9.2f}  {ratio:6.2f}   ({len(rin)}/{len(rout)})")
        else:
            print(f"  [{lo:.1f},{hi:.1f})  {mi:8.2f}  {'none':>9}  {'':6}   ({len(rin)}/{len(rout)})")
    print()
