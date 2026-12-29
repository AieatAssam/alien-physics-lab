"""Files lab-b round-3 requests and the P-0057 review (run from repo root)."""
import json, os

OUT = "out"
def dump(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(obj, f, indent=2)
        f.write("\n")

# --- Review of P-0057 (round-2 runs 001-004 scored in score_P0057_review_2026-12-29.py)
dump(f"{OUT}/reviews/P-0057/lab-b.json", {
    "paper_id": "P-0057",
    "lab": "lab-b",
    "verdict": "replicated",
    "evidence": [f"2026-12-29/r2/lab-b/00{i}" for i in range(1, 5)],
    "comment": ("Four in-domain moving runs (species mixed; N=2,3,4; all pair separations in [3.5,9]; T 30). "
                "RMSE/L vs tracker: 001 (N=4) 0.362, 002 (N=3) 0.313, 003 (N=2) 0.011, 004 (N=4, min sep 3.8) 0.297. "
                "All four are below 3 x 0.6 = 1.8, so the claim replicates. Error is about 0.006 at t<=2 and grows to "
                "about 0.3 by t 30, as the paper says. Nothing here breaks the 0.6 full-run bound inside the stated domain."),
})

# --- Grant: 40 identical repeats of the A-B-C trio (cost 1 + 0.02*3*30 = 2.8 each, total 112 of 120)
trio = [
    {"species": "A", "pos": [5.0, 5.0], "vel": [0.3, 0.0]},
    {"species": "B", "pos": [6.0, 5.0], "vel": [-0.2, 0.2]},
    {"species": "C", "pos": [5.5, 5.9], "vel": [0.0, -0.3]},
]
GRANT_PURPOSE = ("Tonight's grant (Icarus): identical repeat %d of 40 of the moving A-B-C trio at spacing 1.0, T 30. "
                 "Tests whether the 8-body divergence (2026-12-28/r3/lab-b) appears in a 3-body system: "
                 "spread below 0.02 RMSE/L to T 30 means a many-body effect; above 0.1 by t 10 means stochastic.")
for i in range(1, 41):
    dump(f"{OUT}/requests/2026-12-29/r3/lab-b/{i:03d}.json", {
        "request_id": f"2026-12-29/r3/lab-b/{i:03d}",
        "lab": "lab-b",
        "account": "grant",
        "purpose": GRANT_PURPOSE % i,
        "setup": {"particles": trio, "duration": 30.0, "sample_dt": 0.02},
        "instruments": ["tracker", "census"],
    })

# --- Research: sensitivity test. Same trio, particle 0 x nudged by 0.01 and 0.001. Cost 2.8 each.
for idx, dx in ((41, 0.01), (42, 0.001)):
    p = [dict(q) for q in trio]
    p[0] = {"species": "A", "pos": [round(5.0 + dx, 6), 5.0], "vel": [0.3, 0.0]}
    dump(f"{OUT}/requests/2026-12-29/r3/lab-b/{idx:03d}.json", {
        "request_id": f"2026-12-29/r3/lab-b/{idx:03d}",
        "lab": "lab-b",
        "account": "research",
        "purpose": (f"Sensitivity of the trio to a {dx} nudge in particle 0 x. Compare with the grant repeats: "
                    "if the drift grows like the nudge, the dynamics are deterministic but chaotic; if it is the same "
                    "size at any nudge, the noise is process noise."),
        "setup": {"particles": p, "duration": 30.0, "sample_dt": 0.02},
        "instruments": ["tracker"],
    })

# --- Research: exam-shaped 5-body, mixed species, spacing below 1. Cost 1 + 0.02*5*30 = 4.0.
five = [
    {"species": "A", "pos": [4.0, 4.0], "vel": [0.2, 0.1]},
    {"species": "B", "pos": [4.8, 4.2], "vel": [-0.3, 0.0]},
    {"species": "C", "pos": [4.5, 5.0], "vel": [0.1, -0.2]},
    {"species": "A", "pos": [5.5, 4.5], "vel": [-0.2, 0.2]},
    {"species": "B", "pos": [5.2, 5.6], "vel": [0.0, -0.1]},
]
dump(f"{OUT}/requests/2026-12-29/r3/lab-b/043.json", {
    "request_id": "2026-12-29/r3/lab-b/043",
    "lab": "lab-b",
    "account": "research",
    "purpose": ("Exam-shaped 5-body: mixed A/B/C, all moving, nearest separations about 0.8 to 1.1, T 30. "
                "Maps whether the trio's noise floor holds in a denser mixed crowd. Not a claim domain test."),
    "setup": {"particles": five, "duration": 30.0, "sample_dt": 0.02},
    "instruments": ["tracker", "census"],
})
print("filed")
