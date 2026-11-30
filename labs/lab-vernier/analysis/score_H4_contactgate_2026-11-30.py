"""Scores the pre-registered contact-gating test (requests 2026-11-30/r3/lab-vernier/009-014). Stdlib only.

Metric per run: mean separation over samples with |t - 0.60| <= 0.01. Groups: fine (009-011, dt 0.0003),
coarse (012-014, dt 0.001). Null predicts |fine - coarse| <= 0.10. Falsifier: > 0.10 with within-group reproduction.
Also reports min separation per run (must be > 2.0 for a non-contact test).
Usage: python3 -I score_H4_contactgate_2026-11-30.py <repo_root>
"""
import json
import math
import os
import sys

REPO = sys.argv[1]
RES = os.path.join(REPO, "results", "2026-11-30", "r3", "lab-vernier")


def sep(s):
    return math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"])


def run(n):
    r = json.load(open(os.path.join(RES, f"{n:03d}.json")))
    if r.get("status", "ok") != "ok":
        raise SystemExit(f"{n:03d} status {r.get('status')}")
    s = r["samples"]
    at = [sep(x) for x in s if abs(x["t"] - 0.60) <= 0.01 + 1e-9]
    mn = min(sep(x) for x in s)
    return sum(at) / len(at), mn


fine = [run(n) for n in (9, 10, 11)]
coarse = [run(n) for n in (12, 13, 14)]
for tag, grp, ids in (("fine", fine, (9, 10, 11)), ("coarse", coarse, (12, 13, 14))):
    for n, (m, mn) in zip(ids, grp):
        print(f"{tag:6s} {n:03d} sep@0.60={m:.3f} min_sep={mn:.3f} {'non-contact' if mn > 2.0 else 'CONTACT (not a non-contact test)'}")
mf = sum(m for m, _ in fine) / 3
mc = sum(m for m, _ in coarse) / 3
diff = mf - mc
spread = max(max(m for m, _ in fine) - min(m for m, _ in fine), max(m for m, _ in coarse) - min(m for m, _ in coarse))
print(f"group means: fine {mf:.3f}, coarse {mc:.3f}, diff {diff:+.3f}; max within-group spread {spread:.3f}")
if min(mn for _, mn in fine + coarse) <= 2.0:
    print("verdict: inconclusive (a run reached contact)")
elif abs(diff) <= 0.10:
    print("verdict: null holds (no dt effect outside contact) -> consistent with contact-gated H4")
elif spread <= 0.05 * 2:
    print("verdict: FALSIFIER FIRED (dt effect outside contact) -> H4 is not contact-gated")
else:
    print("verdict: inconclusive (difference above 0.10 but within-group spread too large)")
