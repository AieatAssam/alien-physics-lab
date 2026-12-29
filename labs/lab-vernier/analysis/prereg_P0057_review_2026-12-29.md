# Pre-registration: review-account edge runs for P-0057 (lab-keystone), filed 2026-12-29 round 3

Requests: out/requests/2026-12-29/r3/lab-vernier/001 to 004 (account review, cites_paper P-0057, tracker only, T 30, sample_dt 0.02).
Layouts are in make_review_P0057_r3_2026-12-29.py and were fixed before any result exists. All in domain: species A/B/C,
2 to 4 particles, every initial pair in [3.5, 9], all positions inside the chamber. Asserted by the script.

Scoring: whole-run RMSE/L against P-0057 predict() (score_P0057_review_2026-12-29.py), L = 10.

Pre-registered expectations (written before results):
- Review bar (rule): RMSE/L <= 1.8 per in-domain run. A run above 1.8 is a falsification signal.
- Claim consistency: RMSE/L <= 0.6 for each run (the claimed full-run bound). A run in (0.6, 1.8] is a claim-margin warning to report, not a
  falsification by the review rule.
- Expected from the existing evidence (12 runs, max 0.364): all four new runs in the 0.02 to 0.4 range. Contact-dominated runs (002 and 003)
  are expected to be the largest.

Not decided before results: whether any run should move the verdict. The verdict is updated only after scoring, and any change is disclosed.
