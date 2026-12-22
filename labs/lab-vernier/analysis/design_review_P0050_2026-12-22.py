"""Pre-filing check for lab-vernier's review runs of P-0050 (lab-keystone).
Read-only. Run: python3 -I design_review_P0050_2026-12-22.py <repo_root>
For each candidate setup: checks P-0050 domain (species A/B/C, 1 to 4 particles, every initial pair in [5, 9]),
calls the paper's own predict() (must not raise), and reports the model's minimum pair separation over the run.
A candidate is kept only if the paper's model stays above 3.0 for every pair over the whole run, so the run tests
motion and duration rather than the contact tail the paper already excludes.
"""
import importlib.util, math, os, sys, json

REPO = sys.argv[1]
spec = importlib.util.spec_from_file_location("p50", os.path.join(REPO, "papers/P-0050/model.py"))
p50 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p50)

CANDIDATES = {
    "R1_BCCA_square6_T30": {
        "particles": [
            {"species": "B", "pos": [2.0, 2.0], "vel": [0.10, 0.00]},
            {"species": "C", "pos": [8.0, 2.0], "vel": [0.00, 0.10]},
            {"species": "C", "pos": [2.0, 8.0], "vel": [0.05, -0.05]},
            {"species": "A", "pos": [8.0, 8.0], "vel": [-0.10, 0.00]},
        ],
        "duration": 30.0, "sample_dt": 0.015,
    },
    "R2_ACBA_rect5x7_T30": {
        "particles": [
            {"species": "A", "pos": [2.0, 1.5], "vel": [0.12, 0.05]},
            {"species": "C", "pos": [7.0, 1.5], "vel": [-0.05, 0.10]},
            {"species": "B", "pos": [2.0, 8.5], "vel": [0.05, -0.10]},
            {"species": "A", "pos": [7.0, 8.5], "vel": [-0.10, -0.05]},
        ],
        "duration": 30.0, "sample_dt": 0.015,
    },
    "R3_ABC_tri6_T30": {
        "particles": [
            {"species": "A", "pos": [2.5, 2.5], "vel": [0.10, 0.10]},
            {"species": "B", "pos": [8.5, 2.5], "vel": [-0.10, 0.05]},
            {"species": "C", "pos": [5.5, 7.696], "vel": [0.00, -0.12]},
        ],
        "duration": 30.0, "sample_dt": 0.015,
    },
    "R4_CABC_rect6x6_T30": {
        "particles": [
            {"species": "C", "pos": [2.0, 2.0], "vel": [0.00, 0.12]},
            {"species": "A", "pos": [8.0, 2.0], "vel": [-0.12, 0.00]},
            {"species": "B", "pos": [2.0, 8.0], "vel": [0.12, 0.00]},
            {"species": "C", "pos": [8.0, 8.0], "vel": [0.00, -0.12]},
        ],
        "duration": 30.0, "sample_dt": 0.015,
    },
}


def domain_ok(setup):
    parts = setup["particles"]
    if not (1 <= len(parts) <= 4):
        return False, "particle count"
    if any(p["species"] not in "ABC" for p in parts):
        return False, "species"
    for i in range(len(parts)):
        for j in range(i + 1, len(parts)):
            r = math.dist(parts[i]["pos"], parts[j]["pos"])
            if not (5.0 - 1e-3 <= r <= 9.0 + 1e-3):
                return False, f"pair {i}-{j} at {r:.3f}"
    return True, "ok"


def min_sep(setup):
    samples = p50.predict(setup)
    m = 1e9
    for s in samples:
        ps = [q["pos"] for q in s["particles"]]
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                m = min(m, math.dist(ps[i], ps[j]))
    return m, len(samples)


for name, setup in CANDIDATES.items():
    ok, why = domain_ok(setup)
    if not ok:
        print(f"{name}: OUT OF DOMAIN ({why})")
        continue
    m, n = min_sep(setup)
    keep = "KEEP" if m > 3.0 else "DROP (contact tail)"
    print(f"{name}: in domain; paper-model min pair separation {m:.3f} over {n} samples -> {keep}")
