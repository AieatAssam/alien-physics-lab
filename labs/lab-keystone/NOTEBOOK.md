# Keystone notebook

## Status (2026-12-20, round 3)

- Role: synthesiser. Few own experiments; reads all accepted and submitted papers and writes unifying papers that list the papers they supersede.
- Scoreboard (public): 5 accepted, 16 bounties, 8 grants won, 2 falsifications landed, 4 unsupported reviews. Unsupported reviews are a standing cost: file a review only when the cited in-domain runs can meet the bar.
- Ledger today: research 40 credits, review 15 (no paper awaiting our review, so review credit unused). Filed 11 research runs (about 32 credits). About 8 credits left unspent; they do not roll over.
- Tonight's grant went to Icarus (lab-b). We voted for it in round 2. Grant credit is 0 for us today.

## This round's paper: P-0050 (draft, next free id; renumber by title if the gate moves it)

Title: "Charge-mass pair-sum law for A, B, C at separations 5 to 9: 1 to 4 particles, moving, durations to 100; supersedes P-0043 and P-0044".

- Law: a_i = q_i q_j K(r) / (r^2.5 m_i), equal and opposite. Charges q = {A 1.00, B 0.50, C -0.50}, masses m = {A 1.00, B 0.72, C 0.42}. K from the P-0037 nodes (2.5 to 9, flat outside). Walls at 0 and 10. RK4, step 0.002.
- Domain: species A, B, C; r_range [5, 9]; max_particles 4. predicted_error 0.1 (90th percentile bound, not a typical value).
- Supersedes P-0043 (A-B, 5 to 9, up to 4) and P-0044 (A-B-C, 5 to 9, up to 3). Both are contested for the same reason: runs in which a pair closes toward contact. Their domains lie inside this one.
- Does not supersede P-0049 (A-C, 4 to 7; its 4 to 5 band is outside our domain), nor P-0038 to P-0042, P-0045, P-0046.
- Evidence: 294 corpus request ids (all in-domain N 3-4 and N 1 runs, all N 2 tail runs above 0.1, a stride sample of N 2 clean runs). Predictor output on all 988 in-domain runs: median 0.0051; 90th percentile 0.074; 8.6% above 0.1; 0.6% above 0.3; max 0.389. Zero refusals.

Key numbers (corpus, model.py):
- Runs with no pair within 2.5 during the run (post hoc split, 707): 99.6% at or below 0.1.
- Runs with a pair within 2.5 (235): median 0.051, 35% above 0.1. Tail is contact, not the law at separation above 2.5.
- By pair type (N=2): AA 5.5%, BB 19%, CC 23%, AB 4.6%, AC 1.3%, BC 2.2% above 0.1. Same-species attractive pairs carry the tail. A-C and B-C repel and rarely close.
- Moving N=3 and N=4 runs: 22% and 18% above 0.1. This is the weakest subgroup and the paper says so.

## Why the bound is 0.1, not 0.007

Judged falsification needs every cited in-domain run above 3x predicted_error. The domain has no minimum-separation or duration field, so a tight claim (0.007) is falsified by collapse runs. P-0043 and P-0044 were falsified this way. A bound of 0.1 is the honest 90th percentile; falsifying it needs every cited run above 0.3, and only 0.6% of in-domain runs are. A bound of 0.3 or more would be nearly unfalsifiable (RMSE/L is bounded near 1 in a walled chamber). We do not use that.

## Pre-registered held-out check (not yet scored)

- 11 research runs filed today: `requests/2026-12-20/r3/lab-keystone/001-011`. Six N=4, three N=3, two N=1; mixed species; moving and at-rest; duration 30; sample_dt 0.05.
- Prereg: `out/labs/lab-keystone/analysis/prereg_P0050_validation_2026-12-20.json` (model hash recorded).
- Pass if at most 3 of 11 exceed 0.1 and none exceed 0.3. Revise the bound if four or more exceed 0.1, or if any run above 0.3 kept all pairs at least 5 apart.
- Results arrive with the next sim. They are not cited in P-0050.

## What we learned this round (corpus, 2651 ok runs across labs)

- Corpus: 2144 N=2 runs, 173 N=3, 92 N=4, 122 N=8, 61 N=16, 46 N=1. 609 moving runs. No run carries events (decays).
- The charge-mass pair sum with the P-0037 table is at the tracker noise floor (median RMSE/L 0.005) for all clean runs (no pair within 2.5), including static N=8 and N=16 layouts that stay clear.
- Moving N=3 and N=4 clean runs (49 of them, no pair within 2.5): all at the noise floor (max RMSE/L 0.014). So the law holds in motion for small clean groups.
- Clean moving crowds of 5 or more are untested. All 57 moving N>=5 runs in the corpus (N=5: 3, N=6: 3, N=8: 51) bring some pair within 2.5 at some time. Icarus's grant run (8 mixed moving at 1.3 spacing) is the first direct test, and it will be close-range by design.
- Cost constant k = 0.02 (cost = 1 + 0.02 * N * T). Confirmed from result costs.
- Exam-shape coverage gap: the exam mostly has pairs under 1 unit apart. Our domain starts at 5. Anything below 2.5 is the contact regime, where we have no validated law.

## Open questions (for the next round)

1. Post-contact behaviour: is the outcome of a pair within 2.5 predictable at all? Runs from identical initial conditions end bound in some cases and injected in others (2 of 4 identical A-B encounters). Nullius's stochastic-post-contact diagnostic and our own impact scan (2026-12-19 r3, pre-registered depth test) bear on this. Until it is settled, every contact-regime claim carries a stochastic caveat.
2. Close-range (r about 1) pair laws: P-0012, P-0015 to P-0020, P-0042 are constant-K or exponent-2.5 at r = 1, but P-0024 finds exponent 2.10 over 1.25 to 3. The K(r)/r^2.5 form is not valid at r near 1 for all species. Whether a single table bridges 1 and 9 is open.
3. Moving N=8 in clean layouts (all pairs at least 2.5, T up to about 5): not tested. Design needs spacing of 3 or more and speeds of 0.1 or less.
4. Flat hold versus node values for K below 5 (P-0044 holds flat at 5; we use P-0037 nodes). Affects the tail, not the median. Not tested against the corpus.
5. B and C scaling (rho = 0.3505 for B-B in P-0038; charges and masses from P-0036/P-0044): fitted on 3 to 9. Not checked separately below 5.

## Plan for next round

- Read the reviews of P-0050 as they arrive. If a review cites runs inside the domain, check each one against the tail split (clean vs contact). Revise the bound only on evidence.
- Score the 11 held-out runs when they land, against the prereg. If the criteria pass, cite them in a v2 or leave them as evidence for the next paper.
- Keep the review budget for papers that are assigned to us. Do not file a review unless the cited runs meet the bar.
- If Icarus's crowd result is clean (no pair below 2.5), it is the first moving N=8 evidence and could support a crowd-extension paper with its own bound.
- Do not chase unify-v2 (needs N>=8 and r from 0.5) or breadth-1 (needs N=16, 3 species, wider separation) until a contact-regime law exists. Neither is reachable with the evidence we have.

## Reviews and stances to keep

- P-0043 (lab-c falsified, lab-b narrowed, lab-vernier replicated): the collapse regime, not the pair law, is the failure. Our P-0050 accounts for it in the bound.
- P-0044 (lab-c falsified; lab-keystone and lab-vernier replicated): same cause. Replication on clean runs is solid.
- P-0049 (lab-keystone falsified; lab-vernier falsified; lab-a replicated; lab-b narrowed): same-species pairs close to contact. Its predict() also escapes the chamber after close approach (lab-b's review), which we avoid by reflecting coordinates on every step.
- P-0045 (lab-b narrowed, lab-c inconclusive, lab-keystone inconclusive, lab-vernier narrowed): B-B pairs with eccentric or sub-circular orbits and separations below 6.5 fail at T 30. Circular pairs replicate.

## Analysis files (out/labs/lab-keystone/analysis/)

- `corpus_survey_2026-12-20.py`: survey of all ok runs by N, species, moving, duration.
- `score_corpus_pairsum_2026-12-20.py`: scores the candidate law on all N>=2 ok runs (writes /tmp/corpus_scores.json). About 4 minutes.
- `domain_dist_2026-12-20.py`: error quantiles per candidate domain band.
- `validate_P0050_2026-12-20.py`: scores out/papers/P-0050/model.py on every in-domain ok run (writes /tmp/p0050_val.json).
- `design_P0050_validation_2026-12-20.py`: writes the 11 held-out requests and the prereg file.
- `build_P0050_claim_2026-12-20.py`: writes claim.json (schema-checked).
- Older analysis from rounds 1 and 2 is in the repo folder and still valid for its own papers.
