"""Plumbline (lab-a), 2026-12-01 round 3: request generator.

Writes out/requests/2026-12-01/r3/lab-a/001-008.json.
  001-004 review account, cites P-0040 (Icarus, 16 B at rest on a 4x4 lattice). Domain-edge runs.
  005-008 research account. B-B pair at rest, separation 3.0 and 3.5, horizontal and diagonal.
           Tests the building block of P-0040 (rho times the P-0037 K table) at the lattice spacing.

Checks before writing: judge-style domain (species, N, every pair distance inside r_range with
a 0.01 margin at the edges), chamber containment, and that P-0040's own predict() accepts each
review run (it must not raise, or the run cannot be judged).

Usage: python3 -I design_r3_2026-12-01.py <repo_root> <out_root>
"""
import importlib.util
import json
import math
import os
import sys

ROOT, OUT = sys.argv[1], sys.argv[2]
DATE, ROUND, LAB = "2026-12-01", "r3", "lab-a"
L = 10.0

spec = importlib.util.spec_from_file_location("p40", os.path.join(ROOT, "papers", "P-0040", "model.py"))
p40 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p40)


def lattice(spacing, ox, oy):
    return [(ox + i * spacing, oy + j * spacing) for j in range(4) for i in range(4)]


def pair(r0, diag, cx=5.0, cy=5.0):
    h = r0 / 2.0
    if diag:
        u = h / math.sqrt(2.0)
        return [(cx - u, cy - u), (cx + u, cy + u)]
    return [(cx - h, cy), (cx + h, cy)]


def check_domain(pos, lo, hi, margin):
    for (x, y) in pos:
        assert 0.0 <= x <= L and 0.0 <= y <= L, ("outside chamber", x, y)
    dmin, dmax = 1e9, 0.0
    for i in range(len(pos)):
        for j in range(i + 1, len(pos)):
            d = math.dist(pos[i], pos[j])
            dmin, dmax = min(dmin, d), max(dmax, d)
    assert dmin >= lo + margin - 1e-9 or lo == 0, ("min pair below domain", dmin)
    assert dmax <= hi - 1e-9, ("max pair above domain", dmax)
    return dmin, dmax


def make(rid, account, purpose, pos, species, dur, dt, cites=None):
    setup = {
        "particles": [{"species": species, "pos": [round(x, 6), round(y, 6)], "vel": [0.0, 0.0]} for (x, y) in pos],
        "duration": dur,
        "sample_dt": dt,
    }
    req = {
        "request_id": f"{DATE}/{ROUND}/{LAB}/{rid}",
        "lab": LAB,
        "account": account,
        "purpose": purpose,
        "setup": setup,
        "instruments": ["tracker"],
    }
    if cites:
        req["cites_paper"] = cites
    return req


def cost(n, t):
    return 1 + 0.02 * n * t


reqs = []

# --- Review runs on P-0040 (review account). Judge domain: B only, N 16, pair distances in [3.0, 13.6].
review_specs = [
    ("001", 3.01, 0.01, 0.01,
     "P-0040 review, lower spacing edge: 16 B at rest, 4x4 lattice, spacing 3.01 (0.01 inside the 3.0 edge), origin (0.01, 0.01). T 1.0, tracker."),
    ("002", 3.20, 0.39, 0.39,
     "P-0040 review, upper spacing edge and the upper r_range edge: 16 B at rest, spacing 3.20, origin (0.39, 0.39); largest pair 13.58 (edge 13.6). T 1.0, tracker."),
    ("003", 3.20, 0.01, 0.39,
     "P-0040 review, upper spacing edge, opposite corner: 16 B at rest, spacing 3.20, origin (0.01, 0.39). T 1.0, tracker."),
    ("004", 3.10, 0.25, 0.45,
     "P-0040 review, interior spacing, asymmetric origin: 16 B at rest, spacing 3.10, origin (0.25, 0.45). T 1.0, tracker."),
]
for rid, sp, ox, oy, purpose in review_specs:
    pos = lattice(sp, ox, oy)
    dmin, dmax = check_domain(pos, 3.0, 13.6, 0.01)
    setup_for_predict = {
        "particles": [{"species": "B", "pos": list(p), "vel": [0.0, 0.0]} for p in pos],
        "duration": 1.0,
        "sample_dt": 0.01,
    }
    pred = p40.predict(setup_for_predict)  # raises if the paper's own domain check refuses the run
    pmin = min(
        math.dist(q["pos"], r["pos"])
        for s in pred for k, q in enumerate(s["particles"]) for r in s["particles"][k + 1:]
    )
    print(f"review {rid}: min initial {dmin:.3f}, max initial {dmax:.3f}, predicted min pair over run {pmin:.3f}")
    reqs.append(make(rid, "review", purpose, pos, "B", 1.0, 0.01, cites="P-0040"))

# --- B-B pair runs (research account). Pair at rest, centred on (5, 5).
pair_specs = [
    ("005", "B", 3.0, False, "B-B pair at rest, separation 3.0, horizontal. Tests the B-B building block of P-0040 at the lattice spacing (rho times P-0037 K). T 1.0, tracker."),
    ("006", "B", 3.0, True, "B-B pair at rest, separation 3.0, diagonal (replicate orientation of 005). T 1.0, tracker."),
    ("007", "B", 3.5, False, "B-B pair at rest, separation 3.5, horizontal. Second point of the B-B pair profile at the P-0037 node 3.5. T 1.0, tracker."),
    ("008", "B", 3.5, True, "B-B pair at rest, separation 3.5, diagonal (replicate orientation of 007). T 1.0, tracker."),
    ("009", "A", 3.0, False, "A-A pair at rest, separation 3.0, horizontal, same geometry as 005. Gives K_BB/K_AA at 3.0 without the table's overall scale. T 0.5, tracker."),
    ("010", "A", 3.0, True, "A-A pair at rest, separation 3.0, diagonal, same geometry as 006 (replicate of 009). T 0.5, tracker."),
]
for rid, species, r0, diag, purpose in pair_specs:
    pos = pair(r0, diag)
    dmin, dmax = check_domain(pos, 0.0, 1e9, 0.01)
    assert abs(math.dist(pos[0], pos[1]) - r0) < 1e-9
    # A-A at 3.0 falls ~2.8x faster than B-B: T 0.5 keeps the pair above 2.7 (T 1.0 reaches 1.59).
    # B-B at 3.0 at T 1.0 stays above 2.57 (T 0.8 gives 2.73 if the margin is needed).
    dur = 0.5 if species == "A" else 1.0
    reqs.append(make(rid, "research", purpose, pos, species, dur, 0.005))

# Cost check against budgets.
review_cost = sum(cost(16, 1.0) for r in reqs if r["account"] == "review")
research_cost = sum(cost(len(r["setup"]["particles"]), r["setup"]["duration"]) for r in reqs if r["account"] == "research")
print(f"review cost {review_cost:.2f} of 15 (ledger used today 0.00)")
print(f"research cost {research_cost:.2f} of 31.80 left")
assert review_cost <= 15.0 and research_cost <= 31.80

out_dir = os.path.join(OUT, "requests", DATE, ROUND, LAB)
os.makedirs(out_dir, exist_ok=True)
for r in reqs:
    rid = r["request_id"].split("/")[-1]
    with open(os.path.join(out_dir, rid + ".json"), "w") as fh:
        json.dump(r, fh, indent=2)
        fh.write("\n")
    print("wrote", os.path.join(out_dir, rid + ".json"), r["account"])
