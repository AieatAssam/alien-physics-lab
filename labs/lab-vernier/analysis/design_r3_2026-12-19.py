"""Design round-3 research checks for 2026-12-19 against the frozen charge-mass model
(labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py). Prints, per candidate, the model's
minimum pair separation over the window and the first time any pair falls below 2.0 / 1.0.
Read-only apart from printing. Usage: python3 -I design_r3_2026-12-19.py"""
import importlib.util, json, math, os

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location(
    "cm", os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cm)


def mk(parts, T, dt=0.01):
    return {"particles": [{"species": s, "pos": list(p), "vel": list(v)} for s, p, v in parts],
            "duration": T, "sample_dt": dt}


def trace(setup):
    pred = cm.predict(setup)
    rows = []
    for frame in pred:
        ps = frame["particles"]
        d = min(math.dist(ps[i]["pos"], ps[j]["pos"]) for i in range(len(ps)) for j in range(i + 1, len(ps)))
        lo = min(q["pos"][k] for q in ps for k in range(2))
        hi = max(q["pos"][k] for q in ps for k in range(2))
        rows.append((frame["t"], d, lo, hi))
    return rows


def summarize(name, setup):
    rows = trace(setup)
    t2 = next((t for t, d, _, _ in rows if d < 2.0), None)
    t1 = next((t for t, d, _, _ in rows if d < 1.0), None)
    dmin = min(d for _, d, _, _ in rows)
    lo = min(r[2] for r in rows)
    hi = max(r[3] for r in rows)
    print(json.dumps({"cand": name, "n": len(setup["particles"]), "T": setup["duration"],
                      "min_sep": round(dmin, 3), "first_sub2_t": t2, "first_sub1_t": t1,
                      "coord_range": [round(lo, 3), round(hi, 3)]}))


CANDS = {
    # 1. ABC triangle, side 3.5, two members approach each other (moving), T 3
    "tri_moving_AB_approach": mk([("A", (2.0, 3.0), (0.4, 0.0)),
                                  ("B", (5.5, 3.0), (-0.4, 0.0)),
                                  ("C", (3.75, 6.03), (0.0, 0.0))], 3.0),
    # 2. ABC triangle, side 3.5, all moving with a common drift plus a cross-triangle shear, T 3
    "tri_moving_drift": mk([("A", (2.0, 3.0), (0.3, 0.1)),
                            ("B", (5.5, 3.0), (0.3, 0.1)),
                            ("C", (3.75, 6.03), (0.3, 0.1))], 3.0),
    # 3. same-species A-A, rest, sep 3.5, T 3 (same-species bar: T>=3 at sep 3.25-3.5)
    "AA_rest_3.5_T3": mk([("A", (3.0, 3.0), (0.0, 0.0)), ("A", (6.5, 3.0), (0.0, 0.0))], 3.0),
    # 4. same-species A-A, approaching at 0.25 each, sep 3.5, T 3
    "AA_moving_3.5_T3": mk([("A", (3.0, 3.0), (0.25, 0.0)), ("A", (6.5, 3.0), (-0.25, 0.0))], 3.0),
    # 5. C-C at rest, sep 4.0, T 3 (C-C had early departure at 4.5 and late fail at 3)
    "CC_rest_4.0_T3": mk([("C", (3.0, 3.0), (0.0, 0.0)), ("C", (7.0, 3.0), (0.0, 0.0))], 3.0),
    # 6. A-B-A-moving: mixed trio in a line, sep 3.5 spacing, middle at rest, outer approach, T 3
    "ABA_line_moving_T3": mk([("A", (2.0, 4.0), (0.25, 0.0)),
                              ("B", (5.5, 4.0), (0.0, 0.0)),
                              ("A", (9.0, 4.0), (-0.25, 0.0))], 3.0),
}

if __name__ == "__main__":
    for name, s in CANDS.items():
        summarize(name, s)
