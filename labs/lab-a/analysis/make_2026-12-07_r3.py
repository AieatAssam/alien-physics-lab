"""Write lab-a round-3 (2026-12-07) research requests: attractive-pair orbits inside the window.

Design read from design_2026-12-07_r3.py before filing. Rules are the ones in that file's docstring:
pass RMSE/L <= 0.010 per run; refuted if two or more runs in a config > 0.020; discrimination >= 0.010;
the predicted pair separation must stay in [5.2, 9.0] over the whole run (asserted below).

Configs (each run twice: an original and a diagonal mirror, x <-> y, which is a symmetry of the law):
  circ  : near-circular orbits, separation 7.0 to 7.2
  ecc   : eccentric orbits, separation 7.0 to 8.6
  probe : A-B head-on closing, T 4, diagnostic only; separation below 5 is NOT a claim input.
Writes out/requests/2026-12-07/r3/lab-a/NNN.json. Run: python3 -I <this file>
"""
import importlib.util
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
OUT = os.path.join(ROOT, "out/requests/2026-12-07/r3/lab-a")

spec = importlib.util.spec_from_file_location("design", os.path.join(HERE, "design_2026-12-07_r3.py"))
d = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d)

DT = 0.05
T_ORB = 10.0
CONFIGS = [
    # (label, species pair, relative tangential speed, kind)
    ("ORB_AB_circ", ("A", "B"), 1.00),
    ("ORB_BB_circ", ("B", "B"), 0.76),
    ("ORB_CC_circ", ("C", "C"), 1.00),
    ("ORB_AB_ecc", ("A", "B"), 1.10),
    ("ORB_BB_ecc", ("B", "B"), 0.90),
    ("ORB_CC_ecc", ("C", "C"), 1.10),
]


def mirror(pos, vel):
    """Diagonal reflection x <-> y (a symmetry of the isotropic central law)."""
    return [[p[1], p[0]] for p in pos], [[v[1], v[0]] for v in vel]


def req(idx, purpose, particles, duration):
    return {
        "request_id": f"2026-12-07/r3/lab-a/{idx:03d}",
        "lab": "lab-a",
        "account": "research",
        "purpose": purpose,
        "setup": {
            "particles": particles,
            "duration": duration,
            "sample_dt": DT,
        },
        "instruments": ["tracker"],
    }


def particles(species, pos, vel):
    return [{"species": s, "pos": [round(p[0], 6), round(p[1], 6)], "vel": [round(v[0], 6), round(v[1], 6)]}
            for s, p, v in zip(species, pos, vel)]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    files = []
    idx = 0
    for label, pair, vt in CONFIGS:
        pos, vel = d.pair_setup(pair[0], pair[1], vt)
        seps = d.sim(list(pair), pos, vel, T_ORB, DT)
        assert d.window_ok(seps), (label, min(seps), max(seps))
        for variant, (p, v) in [("rep1", (pos, vel)), ("mirror", mirror(pos, vel))]:
            idx += 1
            purpose = (f"Round 3 (2026-12-07) lab-a, {label} {variant}: attractive pair {pair[0]}-{pair[1]} "
                       f"orbiting the centre, T {T_ORB}, tracker only. Pre-registered in "
                       f"design_2026-12-07_r3.py: pass RMSE/L <= 0.010; refuted if >= 2 runs > 0.020; "
                       f"predicted separation kept in [5.2, 9.0].")
            r = req(idx, purpose, particles(pair, p, v), T_ORB)
            files.append((idx, label, variant, seps))
            with open(os.path.join(OUT, f"{idx:03d}.json"), "w") as f:
                json.dump(r, f, indent=2)
                f.write("\n")

    # Diagnostic probe below 5 (not a claim input): A-B head-on closing from 6, speed 0.3 each, T 4.
    idx += 1
    probe_pos = [[3.0, 5.0], [9.0, 5.0]]
    probe_vel = [[0.3, 0.0], [-0.3, 0.0]]
    purpose = ("Round 3 (2026-12-07) lab-a, PROBE_AB_closing: A-B closing head-on from 6, T 4, tracker only. "
               "Diagnostic of the law below separation 5. Not a claim input; no pass or fail rule is set.")
    r = req(idx, purpose, particles(["A", "B"], probe_pos, probe_vel), 4.0)
    with open(os.path.join(OUT, f"{idx:03d}.json"), "w") as f:
        json.dump(r, f, indent=2)
        f.write("\n")

    total = 0.0
    for idx_, label, variant, seps in files:
        print(f"{idx_:03d} {label:12s} {variant:6s} predicted sep [{min(seps):.3f}, {max(seps):.3f}]")
    n_req = idx
    cost = 12 * (1 + 0.02 * 2 * T_ORB) + (1 + 0.02 * 2 * 4.0)
    print(f"requests written: {n_req}; estimated research cost {cost:.2f} of 40 (k = 0.02 assumed)")
