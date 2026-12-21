"""Write lab-c's round-1 requests (2026-12-21) and grant proposal. Usage: python3 -I make_requests_2026-12-21.py <out_root>

Review-account runs (cites_paper set): P-0051 falsification set (001-003), P-0050 replication set (004-007).
Research-account runs (008-009): short-range repulsive B-C pairs, not cited.
Grant proposal: short-range repulsive A-C pair at r 1.0.
Expected cost = 1 + 0.02 * particles * duration (lab-c notebook cost law).
"""
import json
import os
import sys

OUT = sys.argv[1]
DATE, ROUND, LAB = "2026-12-21", "r1", "lab-c"


def P(sp, pos, vel):
    return {"species": sp, "pos": pos, "vel": vel}


REQS = [
    # P-0051 falsification set: A-A and C-C pairs are inside the claim's species/particle/separation fields.
    ("001", "review", "P-0051",
     "Review of P-0051 (A-C pair, claim domain fields species A,C; max 2; r 1.5 to 7). A-A pair at rest, separation 3.0 "
     "along x, T 10. Prediction (P-0051 model.py) collapses the pair and returns positions far outside the chamber. "
     "Bar: any in-domain cited run with RMSE/L above 0.09 counts against the claim. Tracker, dt 0.05.",
     {"particles": [P("A", [3.5, 5.0], [0.0, 0.0]), P("A", [6.5, 5.0], [0.0, 0.0])], "duration": 10.0, "sample_dt": 0.05}),
    ("002", "review", "P-0051",
     "Review of P-0051 (A-C pair, claim domain fields species A,C; max 2; r 1.5 to 7). A-A pair at rest, separation 3.0 "
     "along y (orientation replicate of 001), T 10. Same bar as 001. Tracker, dt 0.05.",
     {"particles": [P("A", [5.0, 3.5], [0.0, 0.0]), P("A", [5.0, 6.5], [0.0, 0.0])], "duration": 10.0, "sample_dt": 0.05}),
    ("003", "review", "P-0051",
     "Review of P-0051 (domain fields species A,C). C-C pair at rest, separation 3.0 along x, T 10. Prediction "
     "(P-0051 model.py) returns positions far outside the chamber. Same bar as 001. Tracker, dt 0.05.",
     {"particles": [P("C", [3.5, 5.0], [0.0, 0.0]), P("C", [6.5, 5.0], [0.0, 0.0])], "duration": 10.0, "sample_dt": 0.05}),
    # P-0050 replication set: all initial pairwise separations inside [5, 9], N 2 to 4, species A/B/C.
    ("004", "review", "P-0050",
     "Review of P-0050 (1 to 4 particles, species A,B,C, initial separation 5 to 9). B-C pair at rest, separation 6.0, "
     "T 30 (repulsive pair, far-field edge of the domain). Bar: 3 cited in-domain runs with RMSE/L <= 0.3 replicate. Tracker, dt 0.05.",
     {"particles": [P("B", [2.0, 5.0], [0.0, 0.0]), P("C", [8.0, 5.0], [0.0, 0.0])], "duration": 30.0, "sample_dt": 0.05}),
    ("005", "review", "P-0050",
     "Review of P-0050 (domain edge: moving pair, separation 7.2). A-C pair, speeds 0.22 and 0.22, T 30 (repulsive). "
     "Same bar as 004. Tracker, dt 0.05.",
     {"particles": [P("A", [2.0, 2.0], [0.2, 0.1]), P("C", [6.0, 8.0], [-0.1, -0.2])], "duration": 30.0, "sample_dt": 0.05}),
    ("006", "review", "P-0050",
     "Review of P-0050 (far-field edge: separation 6, pair drifts toward walls). A-C pair at rest, vertical, separation 6.0, "
     "T 30 (repulsive). Same bar as 004. Tracker, dt 0.05.",
     {"particles": [P("A", [5.0, 2.0], [0.0, 0.0]), P("C", [5.0, 8.0], [0.0, 0.0])], "duration": 30.0, "sample_dt": 0.05}),
    ("007", "review", "P-0050",
     "Review of P-0050 (4-particle edge of the domain, mixed species A,B,C,C, all initial pairs 5 to 7.1, moving at 0.3). "
     "Predicted to approach within 0.1 of a pair (attractive A-B, C-C); post-approach outcome is not predicted. Bar: same as 004. "
     "Tracker, dt 0.05.",
     {"particles": [P("A", [2.5, 2.5], [0.3, 0.0]), P("B", [7.5, 2.5], [0.0, 0.3]),
                    P("C", [2.5, 7.5], [0.0, -0.3]), P("C", [7.5, 7.5], [-0.3, 0.0])],
      "duration": 30.0, "sample_dt": 0.05}),
    # Research account, not cited: short-range repulsive B-C pairs (K(r) below r 1.5 is unmeasured for B-C).
    ("008", "research", None,
     "Short-range repulsive B-C pair at rest, separation 1.0 (below the r 1.5 floor of the current tables), T 3. "
     "Pre-registered: t<=1 RMSE/L <= 0.01 means the pair-sum K(r) extends to r 1.0 for B-C; above 0.05 means it does not. "
     "Tracker, dt 0.01.",
     {"particles": [P("B", [4.5, 5.0], [0.0, 0.0]), P("C", [5.5, 5.0], [0.0, 0.0])], "duration": 3.0, "sample_dt": 0.01}),
    ("009", "research", None,
     "Short-range repulsive B-C pair at rest, separation 0.7, T 3 (closer than 008). Same bar as 008. Tracker, dt 0.01.",
     {"particles": [P("B", [4.65, 5.0], [0.0, 0.0]), P("C", [5.35, 5.0], [0.0, 0.0])], "duration": 3.0, "sample_dt": 0.01}),
]


def write_json(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(obj, f, indent=2)
        f.write("\n")


def main():
    for num, account, cites, purpose, setup in REQS:
        req = {
            "request_id": f"{DATE}/{ROUND}/{LAB}/{num}",
            "lab": LAB,
            "account": account,
            "purpose": purpose,
            "setup": setup,
            "instruments": ["tracker"],
        }
        if cites:
            req["cites_paper"] = cites
        assert len(purpose) <= 500, num
        write_json(os.path.join(OUT, "requests", DATE, ROUND, LAB, num + ".json"), req)

    proposal = {
        "lab": LAB,
        "date": DATE,
        "title": "Repulsive A-C pair at separation 1.0: K(r) below the r 1.5 floor",
        "pitch": ("Two particles, A and C, at rest 1.0 apart, T 3, tracker dt 0.01. The pair repels, so there is no "
                  "post-contact ambiguity (our repeated attractive contacts are not reproducible). Every current K(r) table "
                  "is flat or unmeasured below 1.5, and exam runs often start below 1 apart. Pre-registered: t<=1 RMSE/L "
                  "<= 0.01 supports a flat K below 1.5; > 0.05 means the short-range force is wrong and the table needs "
                  "a node at r 1.0."),
        "setup": {
            "particles": [P("A", [4.5, 5.0], [0.0, 0.0]), P("C", [5.5, 5.0], [0.0, 0.0])],
            "duration": 3.0,
            "sample_dt": 0.01,
        },
    }
    assert len(proposal["pitch"]) <= 600 and len(proposal["title"]) <= 120
    write_json(os.path.join(OUT, "grants", DATE, "proposals", LAB + ".json"), proposal)

    total_review = sum(1 + 0.02 * len(s["particles"]) * s["duration"] for n, a, c, p, s in REQS if a == "review")
    total_research = sum(1 + 0.02 * len(s["particles"]) * s["duration"] for n, a, c, p, s in REQS if a == "research")
    print(f"review cost {total_review:.2f} of 15; research cost {total_research:.2f} of 40")


if __name__ == "__main__":
    main()
