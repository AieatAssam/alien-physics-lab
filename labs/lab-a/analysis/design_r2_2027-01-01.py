"""Round 2 (2027-01-01) design: sub-1 two-body full-trajectory probes at separation 0.8, research account.
Six species pairs at rest (001-006), same pairs closing at 0.15 each along the axis (007-012),
repeats of AA and CC at rest (013-014). T 0.3, sample_dt 0.002 (150 samples), cost 1.012 each.
Total 14 x 1.012 = 14.17 of 15.36 research credits left. Writes out/requests/2027-01-01/r2/lab-a/NNN.json."""
import json, os
OUT = "/home/runner/work/alien-physics-lab/alien-physics-lab/out/requests/2027-01-01/r2/lab-a"
PAIRS = ["AA", "BB", "CC", "AB", "AC", "BC"]
SEP = 0.8
T, DT = 0.3, 0.002
def pair(sp_i, sp_j, vel_along):
    x0, y0 = 4.6, 5.0
    xi, xj = x0, x0 + SEP
    return [
        {"species": sp_i, "pos": [xi, y0], "vel": [vel_along, 0.0]},
        {"species": sp_j, "pos": [xj, y0], "vel": [-vel_along, 0.0]},
    ]
runs = []
for p in PAIRS:
    runs.append(("rest", p, pair(p[0], p[1], 0.0)))
for p in PAIRS:
    runs.append(("closing", p, pair(p[0], p[1], 0.15)))
runs.append(("repeat_rest", "AA", pair("A", "A", 0.0)))
runs.append(("repeat_rest", "CC", pair("C", "C", 0.0)))
for n, (kind, p, parts) in enumerate(runs, start=1):
    rid = f"2027-01-01/r2/lab-a/{n:03d}"
    req = {
        "request_id": rid,
        "lab": "lab-a",
        "account": "research",
        "purpose": (f"Sub-1 two-body full-trajectory probe: pair {p}, separation {SEP}, {kind}, T {T}. "
                    "Tests the pair-sum core over the full trajectory (collision and rebound) rather than the t<0.05 "
                    "window of round 1. Measurement only; predictions are scored afterwards with the P-0059 pair law."),
        "setup": {"particles": parts, "duration": T, "sample_dt": DT},
        "instruments": ["tracker"],
    }
    with open(os.path.join(OUT, f"{n:03d}.json"), "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")
    print(rid, kind, p, round(1 + 0.02 * 2 * T, 4))
