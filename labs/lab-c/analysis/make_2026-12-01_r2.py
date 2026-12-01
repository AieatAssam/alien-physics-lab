"""Generator for lab-c requests, 2026-12-01 round 2. Written and pre-registered before any round-2 result exists.

Review-account runs (cites P-0039), 001-003: domain-edge checks for the A/B pair claim, 2 particles at rest, T 4.0, dt 0.02.
  001 B-B, r0 6.5 (lower edge; BB has no run at 6.5 yet)
  002 A-A, r0 6.5 (lower edge; AA has no run at 6.5 yet)
  003 B-B, r0 7.1 (top of predict()'s accepted range; claim says 7.5)
  Pre-registered verdict rule: a run passes if judged RMSE/L <= 3 x 0.007 = 0.021 against P-0039 predict().
  A run that predict() refuses cannot be judged and is reported as such.

Research-account runs, 004-011: post-contact reproducibility at fixed inputs (A at (2.5,5) and (7.5,5), at rest, tracker, T 4.0).
  004-009 dt 0.002 (six replicates, 2000 samples, the cap)
  010-011 dt 0.003 (two more replicates; with 001-004 from 2026-12-01/r1 this gives six)
  Pre-registered rule (window W = t in [3.5, 4.0], spread = max over runs of pair separation minus min over runs):
    H-random (post-contact outcome not a function of the request): supported if the dt 0.002 group has spread > 0.5 somewhere in W.
    H-dt-grid (outcome fixed by dt, reproducible within dt): supported if the dt 0.002 group has spread <= 0.5 over W
      AND its mean separation at t = 4.0 differs from the dt 0.003 group mean by more than 1.0.
    Otherwise inconclusive. H-random and H-dt-grid can both fail, and the rule does not assume either.
"""
import json, os

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
DATE = "2026-12-01"
ROUND = "r2"
LAB = "lab-c"
OUT = os.path.join(REPO, "out", "requests", DATE, ROUND, LAB)
os.makedirs(OUT, exist_ok=True)

def particle(sp, x, y):
    return {"species": sp, "pos": [x, y], "vel": [0.0, 0.0]}

def write(n, req):
    req["request_id"] = "%s/%s/%s/%03d" % (DATE, ROUND, LAB, n)
    req["lab"] = LAB
    with open(os.path.join(OUT, "%03d.json" % n), "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")

review = [
    (1, "B", "B", 6.5, "Review P-0039 domain edge: B-B at r0 6.5 (lower bound of the claim). Pre-registered pass if judged RMSE/L <= 0.021.", 4.0, 0.02),
    (2, "A", "A", 6.5, "Review P-0039 domain edge: A-A at r0 6.5 (lower bound of the claim). Pre-registered pass if judged RMSE/L <= 0.021.", 4.0, 0.02),
    (3, "B", "B", 7.1, "Review P-0039 domain edge: B-B at r0 7.1 (top of predict()'s accepted range; claim states 7.5). Pre-registered pass if judged RMSE/L <= 0.021.", 4.0, 0.02),
]
for n, s1, s2, r0, purpose, T, dt in review:
    x1 = 5.0 - r0 / 2.0
    x2 = 5.0 + r0 / 2.0
    write(n, {
        "account": "review",
        "cites_paper": "P-0039",
        "purpose": purpose,
        "setup": {"particles": [particle(s1, x1, 5.0), particle(s2, x2, 5.0)], "duration": T, "sample_dt": dt},
        "instruments": ["tracker"],
    })

contact_purpose = "Post-contact reproducibility, identical inputs (A at (2.5,5) and (7.5,5), at rest, T 4.0). Rule: NOTEBOOK 2026-12-01 round 2."
for n, dt in [(4, 0.002), (5, 0.002), (6, 0.002), (7, 0.002), (8, 0.002), (9, 0.002), (10, 0.003), (11, 0.003)]:
    write(n, {
        "account": "research",
        "purpose": contact_purpose,
        "setup": {"particles": [particle("A", 2.5, 5.0), particle("A", 7.5, 5.0)], "duration": 4.0, "sample_dt": dt},
        "instruments": ["tracker"],
    })
print("wrote", len(review) + 8, "requests to", OUT)
