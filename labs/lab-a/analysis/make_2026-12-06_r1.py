"""Lab-a round 1, 2026-12-06: replication and extension of the moving A/B law (P-0043), research account.

Purpose: test P-0043's wider claim where round 3 left gaps: other N=3 layouts (AAA, BBB, not run before),
a second N=4 layout (alternating A-B-A-B square, different from the round-3 AABB square), mixed pairs
moving apart from r0 = 5.3 (the lower edge of the table), and a wall-crossing AB run.

Pre-registered before the data arrive (same rules as round 3):
  - Pass bar per run: RMSE(P-0043 predict, measured)/L <= 0.010. Refutation of a config: >= 2 runs above 0.020.
  - Discrimination: a config counts only if RMSE(law, free flight)/L >= 0.010; below that it is a consistency check.
  - Every run must be in domain (species A/B, N <= 4, every initial pair distance in [5, 9]) and have predicted
    minimum pair separation >= 5.3 over the run (the table's trusted range), else it is not written.

Run: python3 -I out/labs/lab-a/analysis/make_2026-12-06_r1.py
"""
import json
import math
import os
import re

import importlib.util

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location(
    "m", os.path.join(ROOT, "labs/lab-a/analysis/make_2026-12-05_r3_moving.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
P = m.part
DATE, ROUND, LAB = "2026-12-06", "r1", "lab-a"
DT = 0.01

CONFIGS = [
    ("AA_found", [P("A", 8.787, 6.951, 0.274, -0.126), P("A", 3.304, 8.305, -0.254, 0.227)], 3.0, 2, "AA"),
    ("AB_found", [P("B", 1.124, 2.317, -0.028, -0.373), P("A", 2.208, 7.857, -0.014, -0.051)], 3.0, 2, "AB"),
    ("AAA_found", [P("A", 3.09, 8.109, -0.283, 0.265), P("A", 8.003, 2.888, 0.438, 0.057),
                   P("A", 1.902, 1.597, 0.21, -0.183)], 2.0, 2, "AAA"),
    ("BBB_found", [P("B", 7.85, 1.318, 0.526, 0.473), P("B", 1.876, 3.963, -0.291, 0.403),
                   P("B", 5.726, 8.289, 0.13, 0.469)], 3.0, 2, "BBB"),
    ("ABAB_sq", [P("A", 2, 2, 0.3, -0.3), P("B", 8, 2, 0.3, 0.3), P("A", 8, 8, -0.3, 0.3),
                 P("B", 2, 8, -0.3, -0.3)], 2.0, 2, "ABAB"),
    # candidates kept only if they pass the trusted-range check
    ("AA_found_T5", [P("A", 8.787, 6.951, 0.274, -0.126), P("A", 3.304, 8.305, -0.254, 0.227)], 5.0, 2, "AA"),
    ("ABAB_sq_T3", [P("A", 2, 2, 0.3, -0.3), P("B", 8, 2, 0.3, 0.3), P("A", 8, 8, -0.3, 0.3),
                    P("B", 2, 8, -0.3, -0.3)], 3.0, 2, "ABAB"),
]


def check(name, parts, T):
    d = m.pair_dists(parts)
    problems = []
    if any(p["species"] not in ("A", "B") for p in parts):
        problems.append("species")
    if len(parts) > 4:
        problems.append("N")
    if min(d) < 5.0 + 0.01 or max(d) > 9.0 - 0.01:
        problems.append(f"pair distances {min(d):.3f}..{max(d):.3f}")
    for p in parts:
        if not (0.01 <= p["pos"][0] <= 9.99 and 0.01 <= p["pos"][1] <= 9.99):
            problems.append("start too near wall")
    pred = m.simulate(parts, T, DT, law=True)
    mps = m.min_pair_sep(pred)
    if mps < 5.3:
        problems.append(f"predicted min separation {mps:.3f} < 5.3")
    null = m.simulate(parts, T, DT, law=False)
    disc = m.rmse_over_L(null, pred)
    return problems, mps, disc


def main():
    kept = []
    for cfg in CONFIGS:
        name, parts, T, reps, _ = cfg
        problems, mps, disc = check(name, parts, T)
        print(f"{name:18s} T={T:<4} N={len(parts)} minsep {mps:.3f} disc {disc:.4f} "
              f"cost {m.cost(len(parts), T):.2f} {'OK' if not problems else 'DROPPED: ' + '; '.join(problems)}")
        if not problems:
            kept.append(cfg)
    CONFIGS_KEPT = kept

    reqs, log, total = [], [], 0.0
    idx = 0
    for name, parts, T, reps, _ in CONFIGS_KEPT:
        variants = [f"rep{r + 1}" for r in range(reps)]
        if name in ("AA_found", "ABAB_sq", "AA_found_T5", "ABAB_sq_T3"):
            variants.append("mirror")
        for var in variants:
            idx += 1
            ps = m.mirror(parts) if var == "mirror" else parts
            purpose = (f"P-0043 moving-law test, config {name} ({var}). Pass if RMSE/L <= 0.010 vs P-0043 predict(); "
                       f"discriminates if law-vs-null >= 0.010. Pre-registered in make_2026-12-06_r1.py. Tracker.")
            req = {
                "request_id": f"{DATE}/{ROUND}/{LAB}/{idx:03d}",
                "lab": LAB,
                "account": "research",
                "purpose": purpose[:500],
                "setup": {"particles": ps, "duration": float(T), "sample_dt": DT},
                "instruments": ["tracker"],
            }
            assert re.fullmatch(r"\d{4}-\d{2}-\d{2}/r\d+/lab-[a-z0-9-]+/\d{3}", req["request_id"])
            assert req["setup"]["duration"] / DT <= 2000 + 1e-9
            total += m.cost(len(ps), T)
            reqs.append((idx, req))
            log.append({"request_id": req["request_id"], "config": name, "variant": var, "T": T,
                        "cost": round(m.cost(len(ps), T), 4)})

    print(f"\nrequests {len(reqs)}, planned research cost {total:.2f} of 40.00")
    out_dir = os.path.join(ROOT, "out/requests", DATE, ROUND, LAB)
    os.makedirs(out_dir, exist_ok=True)
    for i, req in reqs:
        with open(os.path.join(out_dir, f"{i:03d}.json"), "w") as fh:
            json.dump(req, fh, indent=2)
            fh.write("\n")
    ana = os.path.join(ROOT, "out/labs", LAB, "analysis")
    os.makedirs(ana, exist_ok=True)
    with open(os.path.join(ana, "plan_2026-12-06_r1.json"), "w") as fh:
        json.dump({"plan": log, "total_cost": round(total, 3)}, fh, indent=2)
        fh.write("\n")


if __name__ == "__main__":
    main()
