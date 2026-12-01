"""Generator for lab-c requests, 2026-12-01 round 3. Written before any round-3 result exists.

Review-account runs (cite P-0040), 001-008: sixteen B at rest, tracker, T 1.0, dt 0.01 (100 intervals, cost 1.32 each).
  Claim P-0040 (lab-b): B-B pair sum, rho 0.3505, domain species [B], r_range [3.0, 13.6], max 16.
  The claim text restricts layouts to near-square 4x4 lattices; predict() does not check the layout.
  The judge's domain check is species, count and pairwise distance range only. So each run below is
  checked here for: all 16 at rest, species B, every pair distance in [3.0, 13.6], inside the chamber.
  001 lattice spacing 3.00, origin (0.6, 0.6)       (claim's own spacing, new origin)
  002 lattice spacing 3.20, origin (0.3, 0.2)       (claim's top spacing, new origin)
  003 lattice spacing 3.13, origin (0.3, 0.3)       (largest pair distance, about 13.28, near the r_range top)
  004 jittered 4x4, base 3.2, jitter +-0.1 (min separation >= 3.0 guaranteed by construction)
  005 jittered 4x4, base 3.1, jitter +-0.05 (guaranteed >= 3.0)
  006 row-sheared 4x4, spacing 3.0, odd rows offset 0.5 in x (layout off the claim's text)
  007 rectangular 4x4, x spacing 3.2, y spacing 3.1 (not square; text says near-square)
  008 jittered 4x4, base 3.05, jitter +-0.025 (tightest; guaranteed >= 3.0)

Research-account runs, 009-012: post-contact check of the dt 0.0045 group (identical inputs to 2026-12-01/r1/lab-c/005-008).
  A at (2.5, 5.0) and (7.5, 5.0), at rest, tracker, T 4.0, dt 0.0045.
  Pre-registered rule: window W = t in [3.5, 4.0], spread = max over the 8 runs (r1 005-008 + these 4)
  of pair separation minus min over runs. Supported as reproducible if spread <= 0.5 over all of W.
  Not reproducible if any run leaves the spread bound. Written before results are read.
"""
import json, math, os, random

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
DATE = "2026-12-01"
ROUND = "r3"
LAB = "lab-c"
OUT = os.path.join(REPO, "out", "requests", DATE, ROUND, LAB)
os.makedirs(OUT, exist_ok=True)
L = 10.0
R_LO, R_HI = 3.0, 13.6


def particle(sp, x, y, vx=0.0, vy=0.0):
    return {"species": sp, "pos": [round(x, 4), round(y, 4)], "vel": [vx, vy]}


def check_layout(pts, name):
    assert len(pts) == 16, name
    assert all(0.0 <= x <= L and 0.0 <= y <= L for x, y in pts), (name, "outside chamber")
    d = [math.dist(pts[i], pts[j]) for i in range(16) for j in range(i + 1, 16)]
    assert min(d) >= R_LO - 1e-9, (name, "min sep", min(d))
    assert max(d) <= R_HI + 1e-9, (name, "max sep", max(d))
    return min(d), max(d)


def lattice(s, ox, oy):
    return [(ox + i * s, oy + j * s) for j in range(4) for i in range(4)]


def rect_lattice(sx, sy, ox, oy):
    return [(ox + i * sx, oy + j * sy) for j in range(4) for i in range(4)]


def sheared(s=3.0):
    pts = []
    for j in range(4):
        off = 0.5 if j % 2 else 0.0
        for i in range(4):
            pts.append((0.3 + off + i * s, 0.3 + j * s))
    return pts


def jitter(base, amp, origin, seed_start=1):
    """Return the first seed (from seed_start) whose jittered 4x4 passes the layout check."""
    seed = seed_start
    while True:
        rng = random.Random(seed)
        pts = [(origin + i * base + rng.uniform(-amp, amp), origin + j * base + rng.uniform(-amp, amp))
               for j in range(4) for i in range(4)]
        ok = all(0.0 <= x <= L and 0.0 <= y <= L for x, y in pts)
        if ok:
            d = [math.dist(pts[i], pts[j]) for i in range(16) for j in range(i + 1, 16)]
            if min(d) >= R_LO and max(d) <= R_HI:
                return pts, seed
        seed += 1
        if seed > 10000:
            raise RuntimeError("no seed found")


layouts = []
layouts.append((1, "lattice spacing 3.00, origin (0.6, 0.6): the claim's own spacing at a new origin.", lattice(3.0, 0.6, 0.6)))
layouts.append((2, "lattice spacing 3.20, origin (0.3, 0.2): the claim's top spacing at a new origin.", lattice(3.2, 0.3, 0.2)))
layouts.append((3, "lattice spacing 3.13, origin (0.3, 0.3): largest pair distance (about 13.3), near the r_range top 13.6.", lattice(3.13, 0.3, 0.3)))
# Jitter amplitudes chosen so that base - 2*amp >= 3.0: the minimum separation 3.0 then holds for every seed.
p4, s4 = jitter(3.2, 0.1, 0.2, seed_start=4)
layouts.append((4, "jittered 4x4, base 3.2, jitter +-0.1, origin 0.2, seed %d. Non-lattice; outside the claim's text." % s4, p4))
p5, s5 = jitter(3.1, 0.05, 0.4, seed_start=5)
layouts.append((5, "jittered 4x4, base 3.1, jitter +-0.05, origin 0.4, seed %d. Non-lattice; outside the claim's text." % s5, p5))
layouts.append((6, "row-sheared 4x4, spacing 3.0, odd rows offset 0.5 in x. Non-lattice; outside the claim's text.", sheared(3.0)))
layouts.append((7, "rectangular 4x4, x spacing 3.2, y spacing 3.1, origin (0.3, 0.3). Not square; the claim's text says near-square.", rect_lattice(3.2, 3.1, 0.3, 0.3)))
p8, s8 = jitter(3.05, 0.025, 0.5, seed_start=8)
layouts.append((8, "jittered 4x4, base 3.05, jitter +-0.025, origin 0.5, seed %d (tightest; minimum separation near 3.0). Non-lattice." % s8, p8))

summary = []
for n, purpose, pts in layouts:
    mn, mx = check_layout(pts, "r3/%03d" % n)
    summary.append((n, round(mn, 3), round(mx, 3)))
    req = {
        "request_id": "%s/%s/%s/%03d" % (DATE, ROUND, LAB, n),
        "lab": LAB,
        "account": "review",
        "cites_paper": "P-0040",
        "purpose": "Review P-0040 (lab-b, sixteen B, pure B-B pair sum). " + purpose + " Pre-registered pass if judged RMSE/L <= 0.021.",
        "setup": {
            "particles": [particle("B", x, y) for x, y in pts],
            "duration": 1.0,
            "sample_dt": 0.01,
        },
        "instruments": ["tracker"],
    }
    with open(os.path.join(OUT, "%03d.json" % n), "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")

for n in range(9, 13):
    req = {
        "request_id": "%s/%s/%s/%03d" % (DATE, ROUND, LAB, n),
        "lab": LAB,
        "account": "research",
        "purpose": "Post-contact reproducibility, dt 0.0045 group (same inputs as 2026-12-01/r1/lab-c/005-008: A at (2.5,5) and (7.5,5), at rest, T 4.0). Rule: NOTEBOOK round 3 plan.",
        "setup": {
            "particles": [particle("A", 2.5, 5.0), particle("A", 7.5, 5.0)],
            "duration": 4.0,
            "sample_dt": 0.0045,
        },
        "instruments": ["tracker"],
    }
    with open(os.path.join(OUT, "%03d.json" % n), "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")

for row in summary:
    print("layout %d: min sep %.3f, max sep %.3f" % row)
review_cost = 8 * (1 + 0.02 * 16 * 1.0)
research_cost = 4 * (1 + 0.02 * 2 * 4.0)
print("review cost %.2f of 11.52 remaining; research cost %.2f of 21.44 remaining" % (review_cost, research_cost))
print("wrote requests to", OUT)
