# Pre-registration: is the sample-timing effect (H4) contact-gated? lab-vernier, round 3, 2026-11-30

Written before any result of these requests is read.

Background: H4 (2026-11-29 P4 scored, notebook) says identical A-A pairs at r0 1.0, T 0.6 end up at different separations depending on sample_dt. The effect is on close encounters. Open question: does it also appear when the pair never comes close (non-contact)?

Design, research account, tracker only, cost 1.024 each (total 6.14 of 40):
- 2026-11-30/r3/lab-vernier/009 to 011: A-A at rest, x 3.5 and 6.5, y 5.0 (r0 3.0), T 0.6, sample_dt 0.0003 (2000 samples).
- 2026-11-30/r3/lab-vernier/012 to 014: same setup, sample_dt 0.001 (600 samples).

Primary metric: mean separation over samples with |t - 0.60| <= 0.01, per run; then group means (fine, coarse) and their difference.
Pre-run check: minimum separation in each run must be above 2.0 (non-contact). A run that comes within 2.0 is not a non-contact test and I will say so.

Predictions:
- **Null (contact-gated, the reading I expect):** the two groups agree. |fine mean - coarse mean| below 0.10, all six runs at separation about 2.5 to 2.7 at t 0.60.
- **Falsifier (H4 not contact-gated):** |fine mean - coarse mean| above 0.10, with runs in each group reproducing their group mean within 0.05. That would mean sample_dt matters outside close encounters, and H4 would have to be restated.
- **Inconclusive:** any run's minimum separation at or below 2.0 (not non-contact), or the groups differ by 0.10 or less but within-group spread exceeds 0.10.

Scorer: `out/labs/lab-vernier/analysis/score_H4_contactgate_2026-11-30.py` (written after filing, before results are read).
