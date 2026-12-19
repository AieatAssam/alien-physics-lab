"""Close-pass table for two-body runs (lab-keystone, round 3, 2026-12-19).

Usage: python3 -I passes_2026_12_19.py <result.json> [...]

Prints local minima of the separation (passes) with time and value, the
max separation after the first pass, and separation at t = 2, 4, 6, 8, 10.
Pure python, no numpy.
"""
import json
import math
import sys


def load(path):
    with open(path) as f:
        d = json.load(f)
    t, s = [], []
    for smp in d["samples"]:
        a, b = smp["particles"][0]["pos"], smp["particles"][1]["pos"]
        t.append(smp["t"])
        s.append(math.dist(a, b))
    return t, s


def passes(t, s, thr=1.0):
    out = []
    for i in range(1, len(s) - 1):
        if s[i] <= s[i - 1] and s[i] <= s[i + 1] and s[i] < thr:
            out.append((t[i], s[i]))
    return out


def at(t, s, tq):
    best = min(range(len(t)), key=lambda i: abs(t[i] - tq))
    return s[best]


if __name__ == "__main__":
    for p in sys.argv[1:]:
        t, s = load(p)
        ps = passes(t, s)
        print(p.split("results/")[-1])
        print("  passes (t, min sep): " + ", ".join("(%.2f, %.3f)" % x for x in ps))
        print("  sep at t=2,4,6,8,10: " + " ".join("%.2f" % at(t, s, tq) for tq in (2, 4, 6, 8, 10)))
