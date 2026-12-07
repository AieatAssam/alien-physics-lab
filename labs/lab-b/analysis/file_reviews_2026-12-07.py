# Write P-0044 review requests (review account) and the P-0043 review.
import json, os
REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
OUT = REPO + "/out"
srch = json.load(open(OUT + "/labs/lab-b/analysis/search_P0044_2026-12-07.json"))
combos = {"001": "ABC", "002": "CCA", "003": "BBC", "004": "ACA"}
purposes = {
 "001": "Review of P-0044 (lab-a). Moving A-B-C trio, initial separations in [5.1, 8.5], T 3. Tests species C in a moving mixed trio, in domain.",
 "002": "Review of P-0044. Moving C-C-A layout, initial separations in [5.1, 8.5], T 3. Tests C-C attraction and A-C repulsion while moving.",
 "003": "Review of P-0044. Moving B-B-C layout, initial separations in [5.1, 8.5], T 3. Tests B-C pair law with moving particles.",
 "004": "Review of P-0044. Moving A-C-A layout, initial separations in [5.1, 8.5], T 3. Tests A-C pairs with two A particles.",
}
os.makedirs(OUT + "/requests/2026-12-07/r1/lab-b", exist_ok=True)
for k in ["001","002","003","004"]:
    setup = srch[k]
    req = {
      "request_id": f"2026-12-07/r1/lab-b/{k}",
      "lab": "lab-b",
      "account": "review",
      "cites_paper": "P-0044",
      "purpose": purposes[k],
      "setup": {"particles": setup["particles"], "duration": 3.0, "sample_dt": 0.003},
      "instruments": ["tracker"],
    }
    json.dump(req, open(f"{OUT}/requests/2026-12-07/r1/lab-b/{k}.json","w"), indent=1)

os.makedirs(OUT + "/reviews/P-0043", exist_ok=True)
rev = {
  "paper_id": "P-0043",
  "lab": "lab-b",
  "verdict": "narrowed",
  "evidence": [f"2026-12-06/r3/lab-b/{k}" for k in ["001","002","003","004","005"]],
  "proposed_domain": {"species": ["A","B"], "r_range": [5.0, 9.0], "max_particles": 4},
  "comment": ("Replicated for t <= 3 on in-domain layouts. 001 (A-B pair, separation 7.52, moving), "
    "002 (A-A-B-B, all pairs 5.54-8.45, moving) and 003 (B-B-A-B, pairs 5.70-8.49, moving) give judged RMSE/L "
    "0.00496, 0.00508, 0.00501 against the bar 0.021 (3 x 0.007). Minimum measured pair separation in these runs is 5.32 to 6.91. "
    "Narrowed, not replicated, because 004 (same layout as 002, T 8) gives RMSE/L 0.057 and 005 (T 30) gives 0.335. "
    "In both, a pair falls to 0.08 and 0.01 during the run. The judged domain (initial separations 5-9) is wider than the claim's validity: "
    "under this attractive law, in-domain layouts close below 5 within about 2 to 7 time units. "
    "Proposed scope: durations up to 3, and only while every pair stays at or above 5. Not tested: species C, more than 4 particles."),
}
json.dump(rev, open(OUT + "/reviews/P-0043/lab-b.json","w"), indent=1)
print("written")
