"""Design check for 2026-12-20 round 3 (lab-vernier). Read-only: uses the frozen model only.

For each candidate setup prints the model's minimum pair separation over the run, the first time the model pair
separation drops below 2.0 and 2.5, and the initial pairwise distances (to check the claim's r_range).

Run:  python3 -I design_r3_2026-12-20.py <repo_root>
"""
import importlib.util
import math
import os
import sys

REPO = sys.argv[1] if len(sys.argv) > 1 else "."
spec = importlib.util.spec_from_file_location(
    "cm", os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cm)


def P(sp, pos, vel):
    return {"species": sp, "pos": list(pos), "vel": list(vel)}


def check(name, parts, dur, dt=0.01):
    setup = {"particles": parts, "duration": dur, "sample_dt": dt}
    pred = cm.predict(setup)
    init = [math.dist(parts[i]["pos"], parts[j]["pos"]) for i in range(len(parts)) for j in range(i + 1, len(parts))]
    first = {2.0: None, 2.5: None}
    mn = float("inf")
    for s in pred:
        ps = [p["pos"] for p in s["particles"]]
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                d = math.dist(ps[i], ps[j])
                mn = min(mn, d)
                for thr in first:
                    if first[thr] is None and d < thr:
                        first[thr] = s["t"]
    walls = min(min(p["pos"]) for s in pred for p in s["particles"]), max(max(p["pos"]) for s in pred for p in s["particles"])
    print(f"{name:<34} init_d=[{min(init):.2f},{max(init):.2f}] min_sep={mn:.3f} "
          f"sub2={first[2.0]} sub2.5={first[2.5]} walls=[{walls[0]:.2f},{walls[1]:.2f}]")


if __name__ == "__main__":
    # same-species pairs at the lower edge of the candidate domain, at rest and co-moving
    check("AA sep3.5 rest T6", [P("A", (3, 5), (0, 0)), P("A", (6.5, 5), (0, 0))], 6)
    check("BB sep3.5 rest T6", [P("B", (3, 5), (0, 0)), P("B", (6.5, 5), (0, 0))], 6)
    check("CC sep3.5 rest T6", [P("C", (3, 5), (0, 0)), P("C", (6.5, 5), (0, 0))], 6)
    check("AA sep4 rest T6", [P("A", (3, 5), (0, 0)), P("A", (7, 5), (0, 0))], 6)
    check("AA sep3.5 corot v0.3 T6", [P("A", (3, 5), (0, 0.3)), P("A", (6.5, 5), (0, 0.3))], 6)
    check("CC sep3.5 corot v0.3 T6", [P("C", (3, 5), (0, 0.3)), P("C", (6.5, 5), (0, 0.3))], 6)
    check("AC sep3.5 rest T6", [P("A", (3, 5), (0, 0)), P("C", (6.5, 5), (0, 0))], 6)
    # moving mixed three-body, all initial distances >= 3.5, T 10
    check("ACB line v0.2 T10", [P("A", (1.5, 4), (0.2, 0)), P("C", (5.5, 4), (0, 0)), P("B", (9, 4), (-0.2, 0))], 10)
    check("ABC tri side4 spin T10", [P("A", (3, 3), (0, 0.25)), P("B", (7, 3), (0, -0.25)), P("C", (5, 6.46), (0, 0))], 10)
    check("ABC tri side3.5 v0.2 T10", [P("A", (3, 3), (0.2, 0)), P("B", (6.5, 3), (0.2, 0)), P("C", (4.75, 6.03), (0.2, 0))], 10)
    check("AAB line v0.2 T10", [P("A", (2, 5), (0.2, 0)), P("A", (5.5, 5), (0.0, 0)), P("B", (9, 5), (-0.2, 0))], 10)
