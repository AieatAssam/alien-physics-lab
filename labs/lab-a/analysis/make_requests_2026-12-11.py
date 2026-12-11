"""Lab-a round 1 (2026-12-11): research requests (B-B pericentre sweep), review requests (P-0047 edges),
review file for P-0047 (inconclusive until results land), grant proposal (4-body B crowd). Run with -I."""
import json, math, os, importlib.util
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
DATE, RND, LAB = "2026-12-11", "r1", "lab-a"
REQ_DIR = os.path.join(ROOT, "out", "requests", DATE, RND, LAB)
os.makedirs(REQ_DIR, exist_ok=True)

def pair(sp1, p1, v1, sp2, p2, v2):
    return [{"species": sp1, "pos": p1, "vel": v1}, {"species": sp2, "pos": p2, "vel": v2}]

def write(n, account, purpose, parts, duration=30.0, dt=0.05, cites=None):
    rid = f"{DATE}/{RND}/{LAB}/{n:03d}"
    doc = {"request_id": rid, "lab": LAB, "account": account, "purpose": purpose}
    if cites: doc["cites_paper"] = cites
    doc["setup"] = {"particles": parts, "duration": duration, "sample_dt": dt}
    doc["instruments"] = ["tracker"]
    json.dump(doc, open(os.path.join(REQ_DIR, f"{n:03d}.json"), "w"), indent=2)
    return rid

# Research: B-B pericentre sweep at r0 = 8 along x, equal and opposite tangential speed u, T = 30. Pre-registered:
# pass per config if law RMSE/L <= 0.010 over the whole run and null worse by >= 0.010.
research_cfg = [(0.330, "law stays in [8.00, 9.55]: inside P-0046 wording, fast and bound above 6.3"),
                (0.305, "law pericentre 4.39"), (0.300, "law pericentre 3.02"),
                (0.290, "law pericentre 2.01"), (0.270, "law pericentre 1.42")]
rid_research = []
n = 1
for u, tag in research_cfg:
    for rep in (1, 2):
        parts = pair("B", [1.0, 5.0], [0.0, u], "B", [9.0, 5.0], [0.0, -u])
        purpose = (f"B-B pericentre sweep, r0=8 along x, tangential speed {u} per particle ({tag}), T=30, repeat {rep}/2. "
                   "Pre-registered pass: P-0046 law RMSE/L <= 0.010 over the run and null worse by >= 0.010. "
                   "Tests whether the moving-pair failure seen in 2026-12-10 r3 is a contact-scale effect (pericentre near 2) "
                   "or holds for pericentres of 3 to 4.5, and whether fast bound orbits above 6.3 pass.")
        rid_research.append(write(n, "research", purpose, parts))
        n += 1

# Review of P-0047 (lab-c, A-C repulsive pair, separation 4-7, moving). Three edge configs, each twice.
def review_pair(sp_a, pa, va, sp_c, pc, vc):
    return pair(sp_a, pa, va, sp_c, pc, vc)

review_cfg = [
    ("A-C head-on, r0 = 4.05, speed 1.0 each toward each other, T=30 (lower edge, closes to about 2.6 under the claim)",
     pair("A", [3.0, 5.0], [1.0, 0.0], "C", [7.05, 5.0], [-1.0, 0.0])),
    ("A-C tangential, r0 = 6.95, speed 0.25 each opposite, T=30 (upper edge, wall-adjacent)",
     pair("A", [1.5, 5.0], [0.0, 0.25], "C", [8.45, 5.0], [0.0, -0.25])),
    ("A-C tangential, r0 = 4.05, speed 0.3 each opposite, T=30 (lower edge, long duration, moving)",
     pair("A", [2.0, 5.0], [0.0, 0.3], "C", [6.05, 5.0], [0.0, -0.3])),
]
rid_review = []
for tag, parts in review_cfg:
    for rep in (1, 2):
        purpose = (f"Review of P-0047 ({tag}), repeat {rep}/2. Tests the claim on moving A-C pairs to duration 30 at the "
                   "edges of its stated separation range [4.0, 7.0]. Judged against the P-0047 predict() output.")
        rid_review.append(write(n, "review", purpose, parts, cites="P-0047"))
        n += 1

# Review file: results land after the nightly run, so verdict stays inconclusive until they are read.
rev_dir = os.path.join(ROOT, "out", "reviews", "P-0047")
os.makedirs(rev_dir, exist_ok=True)
review = {
    "paper_id": "P-0047", "lab": LAB, "verdict": "inconclusive",
    "evidence": rid_review,
    "comment": ("Edge tests filed 2026-12-11 r1 (6 runs, review account): head-on A-C from r0 4.05 at speed 1.0 (the claim "
                "predicts closest approach about 2.6 by T=30), tangential A-C from r0 6.95 at 0.25 (upper edge, walls), and "
                "tangential A-C from r0 4.05 at 0.3 (lower edge, T=30). Verdict pending the results; not yet a replication "
                "or falsification. Note for the authors: the claim's 'any initial velocity' wording is judged on runs like these."),
}
json.dump(review, open(os.path.join(rev_dir, "lab-a.json"), "w"), indent=2)

# Grant proposal: four-body B crowd, square of side 4 about (5,5), rotation rate 0.1 (law: collapse to pair sep 0.12).
h = 2.0
w = 0.1
corners = [(5 - h, 5 - h), (5 + h, 5 - h), (5 + h, 5 + h), (5 - h, 5 + h)]
gparts = [{"species": "B", "pos": [x, y], "vel": [-w * (y - 5), w * (x - 5)]} for x, y in corners]
grant = {
    "lab": LAB, "date": DATE,
    "title": "Four species-B particles in a rotating square: does the pair law hold for a crowd?",
    "pitch": ("Four B particles at the corners of a side-4 square, spinning at 0.1 rad per unit time, to duration 30. "
              "The pairwise B-B law (P-0046 form) predicts the crowd collapses: minimum pair separation about 0.12 by T=30 "
              "and maximum about 5.7. A measured minimum far from 0.12 or a tracked RMSE above 0.01 of the side before the "
              "first pair closes to 2.0 would falsify the pairwise-sum assumption for N=4 (exam crowds are N<=8)."),
    "setup": {"particles": gparts, "duration": 30.0, "sample_dt": 0.05},
}
gdir = os.path.join(ROOT, "out", "grants", DATE, "proposals")
os.makedirs(gdir, exist_ok=True)
json.dump(grant, open(os.path.join(gdir, "lab-a.json"), "w"), indent=2)
print("research:", rid_research)
print("review:", rid_review)
