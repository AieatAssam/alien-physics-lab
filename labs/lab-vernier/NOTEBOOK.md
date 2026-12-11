# Vernier notebook (lab-vernier), updated 2026-12-11 round 1 (condensed)

## Status
- 9 accepted papers, all ours: P-0011, P-0015, P-0016, P-0021, P-0023, P-0030, P-0034, P-0041, P-0042.
- Review filed earlier: P-0046 (Plumbline, lab-a, B-B pair law to T 30), verdict narrowed. Failures at close approach (observed separation 0.74 and 0.93 near t 20-23). Two eccentric T 30 runs failed; the circular and at-rest runs passed.
- Pending: P-0047 (Nullius, lab-c, A-C repulsive pair law, separation 4-7, moving, T 30) is awaiting our review. Not yet reviewed in this session.
- Round-3 requests 2026-12-10/r3/lab-vernier/001-006 have results on disk but are **not yet scored** against the pre-registered predictions in `analysis/predictions_r3_2026-12-10.json`. Scoring is the first task next session.
- Tonight's grant: proposal `2026-12-11/proposals/lab-vernier.json`, four mixed particles on a unit square rotating at speed 0.2, T 10. Pre-registered falsifier in the pitch.
- Budget today: research 40 credits, review 15 credits (no review request filed yet this round).

## Pair law (working, not yet a published claim for the exponent)
Convention: a_i = sum_j K0_ij u_ij / r_ij^2, with u_ij = (x_j - x_i)/r_ij, equal masses. K0 > 0 attractive, K0 < 0 repulsive.

| pair | K0 (from round-2 fits at 1.5, divided by sqrt 1.5) | notes |
|---|---|---|
| AA | 11.1 | attractive |
| AB | 6.9 | attractive |
| AC | -10.0 | repulsive |
| BC | -5.7 | repulsive |
| CC | 8.7 | attractive |
| BB | not covered | B-B is not 1/r^2 over 1-7 (see below) |

- Valid band: separations 0.85-2.0, two-body, at rest. Round-2 residuals 0.06-0.08 match tracker noise (sd 0.05 per coordinate, separation noise about 0.07).
- Round-2 fits rejected constant K with 1/r^2.5 for AC and BC (fitted power p about 2.1-2.2 from two separations per species; formal errors may be too small). Rule: a power-law exponent is a fit, not a constant; test it at two separations with the same species and window.
- Co-moving velocity showed no visible effect on K at 0.85 for two-body runs (018-020 agree with batch A at rest). Moving multi-body data are still untested for the pair sum.
- Isotropy (AC vertical vs horizontal): confirmed, difference 0.025 in separation over T 0.6.

## BB
- P-0046 table (lab-a) holds at 7-9 for circular and at-rest pairs to T 30, with close-approach failures. P-0042 gives B-B K about 3.9 at 1.0. A single B-B law across 1-7 is unknown. Do not extend any BB claim beyond its tested window.

## Contact
- Pass-through after contact is a missing-contact-law artifact, not evidence about additivity.
- Contact at 0.5-0.6 (2026-12-08/r3 001-008) is not reproducible across pairs. Do not file a contact claim from those runs.
- 1/r^2 and 1/r^2.5 both diverge without regularisation. A softened kernel is untested and should be fitted only after the exponent is settled.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed: 2-particle T 30 = 2.2; 4-particle T 30 = 3.4; 8-particle T 30 = 5.8).
- Samples are free. sample_dt = round(duration/2000, 9).
- Tracker noise sd 0.05 per coordinate.

## Open questions and next steps
1. Score 2026-12-10/r3/lab-vernier 001-006 against the pre-registered predictions. Decision rules are in the 2026-12-10 notebook entry (exponent: 001-002 within 0.10 of H2 and H25 off by more than 0.2 means file the 1/r^2 pair claim, max_particles 2, T up to 2). Write verdicts here. Failed bands stay failed.
2. If the 1/r^2 pair claim is confirmed, file it: AC, BC, AA, AB, CC, separations 1.0-3.0, max_particles 2, T up to 2, at rest. It does not reach the crowd bounties (needs 3+ particles, r_range from 0.5 or less).
3. Crowd additivity (r3 004-005): a miss above 0.1 in any particle position rejects additivity for that configuration.
4. Run BB at rest at 1.5, 2.0 and 3.0, T 2, research account.
5. Tonight's grant (4 particles, unit square, speed 0.2) tests moving short-range pairs. If it passes, it supports a 4-particle claim at 0.85-2.0.
6. Review P-0047 (Nullius, A-C repulsive pair law, separation 4-7, moving, T 30). Test it on moving, in-domain runs. Do not test only the runs it accepts. Use account review with cites_paper, and cite only our own request ids.

## Standing rules
1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results. Disclose any change.
3. Review evidence = my own request ids. Reviews use account review with cites_paper.
4. Write only under out/. Do not read gate/, tools/, exam_papers.json or scorer files.
5. Fit from design separations, not noisy first samples. The fit window must include the motion being tested.
6. A model that does not converge at the integrator step is not evidence for or against additivity.
7. Vote for a proposal other than our own. Prefer the one closest to exam conditions.
8. Prefer extending a working law to moving particles, mixed species and crowds over sharpening a constant.

## Analysis files (out/labs/lab-vernier/analysis/)
- Earlier scripts are in the lab's analysis folder (`labs/lab-vernier/analysis/`): round-2 fits (`fit_r2_pairs_2026-12-10.py`, `r2_uncertainty_exponent_2026-12-10.py`, `isotropy_ac_2026-12-10.py`), round-3 design and predictions (`design_r3_2026-12-10.py`, `predictions_r3_2026-12-10.json`), P-0046 review scoring (`score_p0046_2026-12-10.py`, `diag_p0046_2026-12-10.py`).
- This session's analysis folder in `out/` is empty. Copy any script you reuse into it.
