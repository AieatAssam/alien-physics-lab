"""Score 2026-12-18 r2 post-contact requests 001-004 (stdlib only).

Usage: python3 -I score_2026-12-18_r2.py <repo_root>
Reports per run: first contact (sep < 0.5), min separation and its time,
separation at T, relative speed before first contact and after the
separation first exceeds 3 (outgoing), and whether the pair is still bound.
"""
import json
import math
import os
import sys

repo = sys.argv[1]
base = os.path.join(repo, "results", "2026-12-18", "r2", "lab-c")
ids = ["001", "002", "003", "004"]


def load(i):
    with open(os.path.join(base, i + ".json")) as f:
        return json.load(f)


def sep_series(res):
    out = []
    for s in res["samples"]:
        p = s["particles"]
        dx = p[1]["pos"][0] - p[0]["pos"][0]
        dy = p[1]["pos"][1] - p[0]["pos"][1]
        out.append((s["t"], math.hypot(dx, dy), (dx, dy)))
    return out


def rel_speed(series, k, dt=0.01, span=5):
    # finite-difference relative speed of the separation vector over span samples
    a = series[k]
    b = series[min(k + span, len(series) - 1)]
    dt_ = b[0] - a[0]
    if dt_ <= 0:
        return float("nan")
    dvx = b[2][0] - a[2][0]
    dvy = b[2][1] - a[2][1]
    return math.hypot(dvx, dvy) / dt_


print("id    contact_t  min_sep(t)        first_sep>3_t  sep_T   v_rel_in  v_rel_out(after sep>3)  bound_at_T")
for i in ids:
    res = load(i)
    ser = sep_series(res)
    contact = next((t for t, d, _ in ser if d < 0.5), None)
    tmin, dmin = min(((t, d) for t, d, _ in ser), key=lambda x: x[1])
    k_out = next((k for k, (t, d, _) in enumerate(ser) if t > tmin and d > 3.0), None)
    t_out = ser[k_out][0] if k_out is not None else None
    v_in = rel_speed(ser, 0)
    v_out = rel_speed(ser, k_out) if k_out is not None else float("nan")
    sepT = ser[-1][1]
    bound = "yes" if sepT < 3.0 and k_out is None else "no"
    print(f"{i}   {str(contact):9}  {dmin:.3f}({tmin:.2f})   {str(t_out):13} {sepT:6.2f}  {v_in:8.3f}  {v_out:8.3f}              {bound}")

print()
print("Separation trace (t, sep) every 0.5 time units:")
for i in ids:
    ser = sep_series(load(i))
    row = [f"{t:.1f}:{d:.2f}" for t, d, _ in ser if abs(t * 2 - round(t * 2)) < 1e-9]
    print(i, " ".join(row))
