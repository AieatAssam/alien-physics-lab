"""Offline design check for the P-0038 review (lab-c, Nullius). No credits.

Loads the paper's own predictor by path (run with python3 -I) and reports, for candidate B-B pair
setups, the predicted minimum separation over the run and the time it first drops to a threshold.
Used only to choose durations so that every review run stays in the claim's domain: the predictor
raises if the predicted separation reaches 2.0 inside the duration, and a run that does would have
no prediction to judge.

Usage: python3 -I design_review_P0038_2026-11-30.py /path/to/papers/P-0038/model.py
"""
import importlib.util
import math
import sys

model_path = sys.argv[1]
spec = importlib.util.spec_from_file_location("p0038", model_path)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

L = 10.0
CANDIDATES = [
    # (label, d0, orientation) ; orientation "x" = horizontal pair, "d" = diagonal pair
    ("edge-low", 2.5, "x"),
    ("node-3.25", 3.25, "x"),
    ("mid-5.0", 5.0, "x"),
    ("mid-7.0", 7.0, "x"),
    ("edge-high", 9.0, "x"),
    ("diag-5.0", 5.0, "d"),
]
DURS = [0.5, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0, 12.0, 14.0, 15.0, 20.0]


def setup(d0, orient, dur):
    c = L / 2
    if orient == "x":
        dx, dy = d0 / 2, 0.0
    else:
        # diagonal: full offset p1 - p0 = (d0/sqrt2, d0/sqrt2), so |p1 - p0| = d0
        dx = dy = d0 / (2 * math.sqrt(2))
    p0 = [c - dx, c - dy]
    p1 = [c + dx, c + dy]
    return {
        "particles": [
            {"species": "B", "pos": p0, "vel": [0.0, 0.0]},
            {"species": "B", "pos": p1, "vel": [0.0, 0.0]},
        ],
        "duration": dur,
        "sample_dt": 0.01,
    }


def min_sep(label, d0, orient, dur):
    s = setup(d0, orient, dur)
    try:
        samples = m.predict(s)
    except ValueError as e:
        return None, str(e)
    seps = []
    for smp in samples:
        p = smp["particles"]
        seps.append((math.dist(p[0]["pos"], p[1]["pos"]), smp["t"]))
    rmin, tmin = min(seps)
    return (rmin, tmin), None


for label, d0, orient in CANDIDATES:
    print(f"== {label}: d0={d0} orient={orient}")
    for dur in DURS:
        res, err = min_sep(label, d0, orient, dur)
        if err:
            print(f"   T={dur:5.1f}: REFUSED ({err})")
        else:
            rmin, tmin = res
            print(f"   T={dur:5.1f}: min separation {rmin:.4f} at t={tmin:.2f}")
