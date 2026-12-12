"""Round 3 (2026-12-12) lab-a requests: B-B velocity-scope test at r0 8.5 and 8.75.
Regimes: at rest (001-004 pairs) and radial-inward eccentric-free starts (005-006 at r0 8.5).
Each design repeated twice. Pre-registered bar in NOTEBOOK: RMSE/L <= 0.010 pass, 0.010-0.020 borderline, > 0.020 fail.
Run: python3 -I make_requests_r3_2026-12-12.py"""
import json, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
OUT = os.path.join(ROOT, "out/requests/2026-12-12/r3/lab-a")
os.makedirs(OUT, exist_ok=True)

def pair(r0, vr):
    # particles on the x axis about (5,5); vr = inward speed each (0 for at rest)
    return [{"species": "B", "pos": [round(5 - r0 / 2, 4), 5.0], "vel": [vr, 0.0]},
            {"species": "B", "pos": [round(5 + r0 / 2, 4), 5.0], "vel": [-vr, 0.0]}]

DESIGNS = [
    ("BBREST_r0-8.50", 8.5, 0.0, "B-B at rest, r0 8.5, T 30. Head-on fall to close approach."),
    ("BBREST_r0-8.75", 8.75, 0.0, "B-B at rest, r0 8.75, T 30. Head-on fall to close approach."),
    ("BBRAD_r0-8.50_vr0.15", 8.5, 0.15, "B-B radial inward, r0 8.5, 0.15 inward each, T 30."),
]
PRE = "Pre-registered: RMSE/L <= 0.010 pass, 0.010-0.020 borderline, > 0.020 fail; repeats must agree."
n = 0
for name, r0, vr, text in DESIGNS:
    for rep in (1, 2):
        n += 1
        req = {
            "request_id": f"2026-12-12/r3/lab-a/{n:03d}",
            "lab": "lab-a",
            "account": "research",
            "purpose": f"{name} rep{rep}: {text} {PRE}",
            "setup": {"particles": pair(r0, vr), "duration": 30.0, "sample_dt": 0.05},
            "instruments": ["tracker"],
        }
        with open(os.path.join(OUT, f"{n:03d}.json"), "w") as f:
            json.dump(req, f, indent=2)
        print(n, name, rep, req["setup"]["particles"])
