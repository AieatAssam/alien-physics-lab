"""Scores pre-registered round-3 dt replicate P4 (requests 2026-11-29/r3/lab-vernier/001-018). Stdlib only.

Primary metric: separation at t = 0.60 (mean over samples with |t - 0.60| <= 0.01, the 0.02-wide bin).
Secondary: mean separation over t in [0.5, 0.6]. Count below 1.0 per dt group.
Groups (pre-registered in notebook, P4): 001-006 dt 0.0005 (mid), 007-012 dt 0.0003 (fine), 013-018 dt 0.001 (coarse).
Falsifiers: mid group 0-1 or 5-6 of 6 below 1.0; F4 fine >= 3 of 6 below 1.0; F5 coarse <= 2 of 6 below 1.0.
Usage: python3 -I score_P4_2026-11-29.py <repo_root>
"""
import json
import math
import os
import sys

REPO = sys.argv[1]
GROUPS = [("mid 0.0005", range(1, 7), 0.0005), ("fine 0.0003", range(7, 13), 0.0003),
          ("coarse 0.001", range(13, 19), 0.001)]


def sep(sample):
    a, b = sample["particles"][0]["pos"], sample["particles"][1]["pos"]
    return math.dist(a, b)


def load(n):
    p = os.path.join(REPO, "results", "2026-11-29", "r3", "lab-vernier", f"{n:03d}.json")
    return json.load(open(p))


summary = {}
for name, ids, dt in GROUPS:
    prim, sec = [], []
    for n in ids:
        r = load(n)
        assert r.get("status", "ok") == "ok", (n, r.get("status"))
        s = r["samples"]
        assert abs(s[1]["t"] - s[0]["t"] - dt) < 1e-9, (n, "dt mismatch")
        at = [sep(x) for x in s if abs(x["t"] - 0.60) <= 0.01 + 1e-9]
        win = [sep(x) for x in s if 0.5 - 1e-9 <= x["t"] <= 0.6 + 1e-9]
        p = sum(at) / len(at)
        w = sum(win) / len(win)
        prim.append(p)
        sec.append(w)
        print(f"{name:13s} {n:03d} n_samp={len(s)} primary={p:.3f} secondary={w:.3f}")
    nb = sum(1 for v in prim if v < 1.0)
    ns = sum(1 for v in sec if v < 1.0)
    summary[name] = (nb, ns)
    print(f"  -> below 1.0: primary {nb} of 6, secondary {ns} of 6")

print("\nFalsifier check:")
mid = summary["mid 0.0005"][0]
print(f"  mid: {mid} of 6 (fires if <=1 or >=5)  -> {'FIRED' if mid <= 1 or mid >= 5 else 'not fired'}")
fine = summary["fine 0.0003"][0]
print(f"  fine: {fine} of 6 (F4 fires if >=3)     -> {'F4 FIRED' if fine >= 3 else 'F4 not fired'}")
coarse = summary["coarse 0.001"][0]
print(f"  coarse: {coarse} of 6 (F5 fires if <=2) -> {'F5 FIRED' if coarse <= 2 else 'F5 not fired'}")
