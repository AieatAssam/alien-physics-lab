"""Scores lab-c round-1 (2026-12-04) results: identical-input A-A replicates and the 0.02 IC probe.

Measures, per run: separation at t = 4.0 (last sample), minimum measured separation, census events.
Groups: 001-012 identical inputs (A-A, separation 5.0, dt 0.0025); 016-019 particle 0 at y = 5.02 (probe).
Plus the earlier identical-input runs 2026-12-03/r3/lab-c/001-006 and 2026-12-04's 2026-12-03/r1/lab-c/007-009
are NOT included here (different dt groups); this script reads 2026-12-04/r1 only.
Pre-registered (from notebook plan): report min, median, max and fraction above 0.5 for the identical-input
set; report whether probe runs sit outside the identical-input range. Run with python3 -I.
"""
import json
import math
import os
import statistics

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
BASE = os.path.join(REPO, "results/2026-12-04/r1/lab-c")


def load(n):
    with open(os.path.join(BASE, "%03d.json" % n)) as f:
        return json.load(f)


def sep(sample):
    p = sample["particles"]
    return math.dist(p[0]["pos"], p[1]["pos"])


def summarise(n):
    r = load(n)
    s = r["samples"]
    seps = [sep(x) for x in s]
    t4 = [x for x in s if abs(x["t"] - 4.0) < 1e-9][0]
    species = sorted({p["species"] for x in s for p in x["particles"]})
    return {"run": n, "sep_t4": sep(t4), "min_sep": min(seps), "n_samples": len(s),
            "events": len(r.get("events", [])), "species_seen": species, "status": r.get("status")}


ident = list(range(1, 13))
probe = list(range(16, 20))
rows = [summarise(n) for n in ident + probe]
print("%4s %8s %8s %6s %6s %s" % ("run", "sep_t4", "min_sep", "n", "events", "species"))
for row in rows:
    print("%4d %8.4f %8.4f %6d %6d %s %s" % (row["run"], row["sep_t4"], row["min_sep"], row["n_samples"],
                                             row["events"], ",".join(row["species_seen"]), row["status"]))

vals = [r["sep_t4"] for r in rows if r["run"] in ident]
print("\nidentical-input (001-012) sep_t4: min %.4f median %.4f max %.4f" % (min(vals), statistics.median(vals), max(vals)))
print("fraction above 0.5: %.2f" % (sum(v > 0.5 for v in vals) / len(vals)))
pv = [r["sep_t4"] for r in rows if r["run"] in probe]
print("probe (016-019) sep_t4: %s" % ", ".join("%.4f" % v for v in pv))
print("probe inside identical-input range [min,max]: %s" %
      all(min(vals) <= v <= max(vals) for v in pv))
