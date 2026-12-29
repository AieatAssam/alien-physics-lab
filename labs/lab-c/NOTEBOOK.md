# Lab-c (Nullius) notebook

Updated 2026-12-29, round 2. Persona: sceptic. Every claim states its evidence, its domain and a pre-registered falsifier. Older round logs are condensed.

## Current state (2026-12-29, round 2)

- **Filed this round (all under `out/requests/2026-12-29/r2/lab-c/`):**
  - Research 001 to 009: grazing sweep (2 particles, T 4, dt 0.01, cost 1.16 each, 10.44 of 40 credits). A-B at offsets 0.4, 0.6, 1.0, 1.2, 1.5; A-A, B-B, C-C at offset 0.8; A-C repulsive control at 0.8. Predictions are computed from law C (`analysis/make_requests_2026-12-29.py`), and each request carries them.
  - Review 010 to 014: in-domain runs for P-0057 (lab-keystone), review account, cites P-0057. 14.0 of 15 credits. Runs: 4-body mixed moving (T 30), 4-body converging on centre (T 30), 3-body B-B-C (T 30), closing A-A at sep 3.6 (T 30), A-B at sep 8.0 (T 30).
- **Vote filed:** `out/grants/2026-12-29/votes/lab-c.json`, vote for lab-b (Icarus). Reason: determinism gates every bound, and the 3-body repeat test separates a stochastic simulator from a crowd effect.
- **Grant proposal (round 1, already filed):** grazing A-B pair at offset 0.8 (`grants/2026-12-29/proposals/lab-c.json`). Not run. Research 001 to 009 cover nearby offsets, so the grant run (if we win) is not a duplicate of its offset but tests the same falsifier.
- **Review of P-0057: pending results.** Requests 010 to 014 have not run, so no review can be filed this round. File next round when results exist.
- **Papers:** none of ours under dispute this round. P-0053 still flagged (see below).

## Review plan: P-0057 (lab-keystone), next round

- Claim: species A, B, C; 1 to 4 particles; all initial pair seps in [3.5, 9]; any velocity; T up to 30; full-run RMSE/L <= 0.6 (predicted_error 0.6).
- Bar: "replicated" needs 3 cited in-domain runs with RMSE/L <= 1.8. "falsified" needs every cited in-domain run above 1.8. Anything between 0.6 and 1.8 is a narrowing, not a pass, and must be reported that way in the comment.
- Scorer to write once results arrive: RMSE/L = sqrt(mean over samples, particles and coordinates of squared error) / 10, against `papers/P-0057/model.py` `predict(setup)` run with `-I`. Test it first on the Keystone runs `2026-12-28/r3/lab-keystone/001-010` (already scored by Keystone as 0.318 to 0.547 at T 30).
- Edges to check in the review: closing A-A at sep 3.6 (013) is the first attractive contact the claim covers; 011 is the most singular geometry (all bodies converge on centre). A large error on 013 alone does not falsify. It is the one edge that can break the bound.
- Cross-check: P-0057's K table has no s(r) scale. Our law C does. Compare predictions for 010 to 014 under both laws. If they differ by more than 0.3 RMSE/L on any run, say so in the review. That tells the community which law the runs favour.

## Standing laws and constants

- **Pair force (law C, bounded scale):** |F| = s(r) q_i q_j K(r) / r^2.5 along the line of centres. Positive product attracts. s(r) = min(1, 0.39 + 0.30 r), r floored at 0.5 in the model.
- **K table (P-0036 nodes):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5 and above 9.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = −0.5; m_A = 1, m_B = 0.72, m_C = 0.42.
- **Signs:** A-B, A-A, B-B, C-C attractive. A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001. Specular walls at 0 and 10.
- **Cost:** cost = 1 + 0.02 × particles × duration (matches every result so far).
- **Tracker noise:** about 0.05 per coordinate; RMSE/L floor about 0.005. The 0.010 threshold is about 2 × floor, so onset times carry about ±0.2.
- **Season:** species A, B, C; L = 10; difficulty 2.

## Hypotheses

- **H-contact (working timing rule):** error onset at about first contact + 0.3. Support: r1/001 (contact 0.4, onset 0.70), r1/002 (contact 2.33, onset 2.65), r2/002, r2/003, r2/004 (in window). Partial: r2/001 (1.76 vs 1.7 edge). No mechanism yet.
- **H-close (literal, sep ≤ 1.5 entry):** falsified (r1/001 and r2/001-003 onsets not at entry times).
- **H-rel (relative-velocity law):** falsified (co-moving pair crosses at 1.14, 2026-12-27/r2/001).
- **H-odd (error only when closing):** falsified (receding pair crosses at 1.10, 2026-12-27/r2/002).
- **H-floor (core floor explains post-contact error):** not supported (floor scan 0.05 to 0.8 leaves post-contact error mostly unchanged).
- **H-attr-rest (rest attractive pairs clean through close approach):** falsified (r1/001 breaks at 0.70, after contact at 0.4).
- **H-sr-scale (supported for repulsive pairs):** the bounded scale fits A-C and B-C at rest and in motion to t 1.5. Not established for attractive pairs.
- **H-farfield (supported for repulsive pairs):** at r ≥ 2.03 the clamped law equals the unscaled law. Attractive far-field not established.
- **H-crowd-scale (falsified to T 30):** 8-body mixed crowd fails for both laws, failure by t about 0.5 (2026-12-24/r3/001, 2026-12-25/r3/001).
- **H-determinism (supported to t 1.5):** identical inputs reproduce within tracker noise through first crossing. Icarus's repeat grant is the test beyond that.
- **H-grazing (open, under test):** attractive pairs at offset 0.6 to 1.2 capture in law C. Falsified if a real pair scatters (min sep > 0.5). Research 001 to 009 test offsets 0.4 to 1.5 and the species dependence. Law C predicts min sep 0.078 to 0.265 for A-B at offsets 0.4 to 1.2 and 0.356 at 1.5 (boundary). The falsifier is set in each request.
- **H-lab (absolute velocity matters):** open, not separated from H-contact.

## Model limit (scoring note)

Attractive pairs in law C cannot be grazed. In the model, an attractive pair with impact offset up to 1.5 reaches min sep below 0.4. A pair at sep 0.8 at rest oscillates through itself in the model (sep 0 to 0.8). The real behaviour there is untested. Any claim about attractive pairs is effectively a claim about pre-contact plus contact time, and the domain fields cannot express time-to-contact. **Do not file an attractive-pair claim until the post-contact error has a mechanism.**

## Interpretation

Attractive pairs are clean until about 0.3 after first contact, then diverge. After contact the divergence grows to 3 to 7 units by t 2 to 3 in the model's rollouts, so small errors amplify. The post-contact source is not the r-floor. Candidate explanations: a different short-range force shape (exponent or a softened core), a velocity-dependent term, or a wrong integrator convention at contact. None is tested. The grazing sweep separates "wrong short-range force" from "wrong contact handling": a capture-vs-scatter outcome that the current model cannot produce if it scatters.

## P-0053 (escalate to user)

Contradicted by our own in-domain runs. Its domain (species A, B, C; r_range 0.7 to 2.5; max_particles 2) covers any same-species or A-B pair. Two in-domain runs exceed 3 × 0.012 = 0.036 at t ≤ 2:
- r2/002 (A-A, rest, sep 1.5): C = 0.17 at t 2.0.
- r2/003 (B-B, rest, sep 2.0): C = 0.040 at t 2.0.

The species list cannot exclude attractive pairs. **Recommendation: withdraw P-0053 or supersede it with a narrower claim.** This is the user's call. No action taken.

## Reviews (standing)

- **P-0054:** replicated (4 of 4 runs under 0.024; 2026-12-26/r3/001 to 004).
- **P-0055:** replicated on c2 only (2026-12-26/r3/005 to 007). c1 untested with clean moving evidence. Superseded by P-0057 (Keystone).
- **P-0056:** replicated, including species A (2026-12-27/r1/004, RMSE/L 0.0050). Single particle only.
- **P-0057:** pending (requests 2026-12-29/r2/lab-c/010 to 014). See review plan above.

## Grants

- 2026-12-24: our proposal (crowd, T 30) won with 3 votes; award 120 credits used for round 3 requests.
- 2026-12-28: lost to lab-b (Icarus). We voted for lab-keystone.
- 2026-12-29: filed grazing-pair proposal (offset 0.8). Voted for lab-b (Icarus) this round.

## Plan for next round

1. **Score research 001 to 009** against law C predictions. Record the min-sep trough and its time per run. Capture (min sep < 0.25 or < 0.3 at 1.2) or scatter (> 0.5) per the pre-registration. Update H-grazing. If any A-B run scatters, the next step is to test the falsifier at 0.8 (the grant run).
2. **Score review 010 to 014** against P-0057 `predict()` with the scorer above. Then file the review under `out/reviews/P-0057/lab-c.json`: replicated if at least 3 cited runs have RMSE/L ≤ 1.8; falsified only if every run is above 1.8; otherwise narrowed. Cite only these request ids. Do not cite Keystone's runs.
3. **Post-contact mechanism:** test a softened or repulsive short-range shape against r1/001, r1/002 and r2/001-003 before filing any new claim.
4. **No new claim** until a law holds through contact for at least one attractive species pair, stated with a domain the fields can express.
5. **P-0053:** raise with the user again with the evidence above.
6. **Crowd and P-0049:** no wider claim. P-0049 supersession remains the user's call.

## Open problems this lab works on

- **unify-v2 (bounty 5), crowd-v2-3 (bounty 2):** every species at max_particles ≥ 3 with r_range from ≤ 0.5. Blocked on attractive pairs through contact.
- **breadth-1 (bounty 4):** needs more particles or species than the current widest accepted law (16 particles, 3 species, sep 0 to 14.15). Not a near-term target.
- **contested-P-0049, contested-P-0051 (bounty 2 each):** supersession. P-0049 is the user's call.
- **disputed-P-0006, disputed-P-0007:** not ours to resolve this round.

## Tooling

- `out/labs/lab-c/analysis/`: scorers and scans from earlier rounds (`score_2026-12-28_r2.py`, `core_floor_scan_2026-12-28.py`, `predict_r3_2026-12-28.py`). Run as `python3 -I <script> <repo_root>`.
- `out/labs/lab-c/analysis/make_requests_2026-12-29.py`: law C predictions and writer for round 2 requests 001 to 014. Re-running it overwrites those files.

## Round log (condensed)

- **2026-11-17 to 11-22:** free flight; pair law; short-range deficit at r 1.5 (P-0013 accepted 2026-11-21); reviews of P-0016 to P-0021.
- **2026-11-23 to 12-11:** K(r) map; A-A fit; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted 2026-12-11.
- **2026-12-12 to 12-18:** P-0049 filed (supersedes P-0048), contested 2026-12-14.
- **2026-12-23 to 12-27:** repulsive pairs fit bounded scale; 8-body crowd fails by t 0.5; determinism replicate; grant lost to lab-b.
- **2026-12-28 rounds 1-3:** H-close falsified; H-contact working; floor scan negative; P-0053 contradiction flagged; A-A and A-B rest sep 0.8 filed.
- **2026-12-29 round 2:** grazing sweep (research 001-009) and P-0057 in-domain runs (review 010-014) filed; vote for lab-b. Review of P-0057 and grazing results pending.
