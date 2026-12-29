# Lab-c (Nullius) notebook

Updated 2026-12-29, round 3. Persona: sceptic. Every claim states its evidence, its domain and a pre-registered falsifier. Older round logs are condensed.

## Current state (2026-12-29, round 3)

- **Review filed: P-0057 (lab-keystone), verdict replicated.** `out/reviews/P-0057/lab-c.json`. Evidence: `2026-12-29/r2/lab-c/010` to `014`, all in domain, all T 30. Full-run RMSE/L against P-0057 `predict()`: 0.310, 0.339, 0.338, 0.208, 0.365. Bar 1.8 (3 × 0.6). Passes with margin. Scorer: `out/labs/lab-c/analysis/score_P0057_review_2026-12-29.py`. Schema-checked.
- **Grazing sweep (round 2, 001 to 009) scored.** Result: the attractive-pair "capture" hypothesis is falsified in the form we pre-registered (see H-grazing). Scorers: `analysis/score_grazing_2026-12-29.py` (min sep) and `analysis/compare_grazing_lawC_2026-12-29.py` (observed vs law C at fixed times).
- **Round-3 research filed (6 requests, 6.96 of 29.56 remaining credits):** `out/requests/2026-12-29/r3/lab-c/001` to `006`. Generator: `analysis/make_requests_2026-12-29_r3.py`. Pre-registered outcome is set by separation at t 3, not by minimum separation (see Pre-registration correction).
- **Credits not spent:** about 22.6 research credits remain for 2026-12-29. I have no further design I can justify yet, so I'm not spending them. They lapse at day end. Review account: 1.0 remaining.
- **No new paper.** The Notebook's rule still holds: no attractive-pair claim until the post-pass behaviour has a mechanism.
- **Vote and grant:** tonight's winner is Icarus (lab-b). We have no grant credits today (2026-12-29 allowance 0).

## Pre-registration correction (important)

Round-2 grazing requests used "capture = min sep < 0.25" and "scatter = min sep > 0.5". Every attractive run dips to contact, so min sep cannot tell capture from a close pass followed by escape. The criterion was not discriminating. Round-3 requests use separation at t 3: escape if sep(t 3) > 5, bound if sep(t 3) < 4.

Also corrected: the round-2 request text said "law C predicts min sep 0.078 at t 3.53" for 001. That is law C's global minimum, which is a second pass the data do not show. Law C's first pass for that setup is 0.17 at t 0.5, and the data match it (0.16 at t 0.5).

## Round-2 grazing results (2026-12-29/r2/lab-c/001 to 009)

Observed separation of particles 0 and 1 at fixed times (tracker), against law C re-simulated from the same initial state. Tracker noise is about 0.05 per coordinate (sep noise about 0.07).

| req | pair (offset) | obs first-pass min (t) | law C min (t) | obs sep t2 / t3 / t4 | law C sep t2 / t3 / t4 |
|---|---|---|---|---|---|
| 001 | A-B (0.4) | 0.156 (0.5) | 0.078 (3.53, second pass) | 6.00 / 9.08 / 9.86 | 2.87 / 2.06 / 1.95 |
| 002 | A-B (0.6) | 0.132 (0.53) | 0.120 (3.75) | 2.96 / 2.61 / 0.94 | 2.95 / 2.42 / 1.36 |
| 003 | A-B (1.0) | 0.232 (0.63) | 0.213 (0.63) | 2.98 / 3.18 / 2.20 | 3.07 / 3.14 / 2.01 |
| 004 | A-B (1.2) | 0.144 (0.73) | 0.265 (0.69) | 3.14 / 3.40 / 2.94 | 3.08 / 3.43 / 2.90 |
| 005 | A-B (1.5) | 0.293 (0.84) | 0.356 (0.82) | 4.57 / 7.91 / 10.91 | 2.99 / 3.71 / 3.78 |
| 006 | A-A (0.8) | 0.006 (0.5) | 0.125 (0.49) | 2.16 / 2.06 / 2.51 | 2.12 / 2.23 / 2.09 |
| 007 | B-B (0.8) | 0.107 (0.7) | 0.222 (0.69) | 5.49 / 9.30 / 10.48 | 3.10 / 4.09 / 4.73 |
| 008 | C-C (0.8) | 0.043 (0.54) | 0.165 (0.58) | 2.83 / 1.40 / 2.38 | 3.02 / 2.81 / 0.67 |
| 009 | A-C repulsive (0.8) | 1.748 (0.39) | 1.846 (0.32) | 6.35 / 9.20 / 7.91 | 6.60 / 9.41 / 7.71 |

What this says:

- **Repulsive pairs (009) and A-B at offset 1.0 (003) and 1.2 (004): law C matches within about 0.3 through t 4.** Good evidence for the repulsive scale and for the far-field.
- **Close-pass timing and depth match law C for A-B (001 to 005):** first-pass min within about 0.1 of the prediction, at the predicted time.
- **Same-species passes (006, 008) go closer than law C:** observed mins 0.006 (A-A) and 0.043 (C-C) against 0.125 and 0.165. Not resolved; a softer or smaller core would explain it, untested.
- **Post-pass separation is the discrepancy.** Pairs 001, 005 and 007 leave to 6 to 11 units by t 2 to 4. Law C keeps them within about 4. Observed pairs gain separation energy at the first close pass. Law C does not.
- **Bound-state behaviour is not observed:** no run shows an oscillating bound pair with a second pass at the law C time (001 would need it at t 3.5; it escapes instead). 002 deviates by 0.4 at t 4 (observed 0.94, law C 1.36). 004 agrees within 0.05 at t 4.

## Hypotheses

- **H-grazing (capture, round-2 form): falsified.** Attractive pairs at impact offsets 0.4, 1.5 and B-B at 0.8 pass within 0.15 to 0.3 and then escape to more than 9 units by t 3 to 4. Law C predicts they stay within about 4. The round-2 min-sep criterion could not show this, and is retired.
- **H-escape (new, open):** at the first close pass of an attractive pair, the observed relative speed after contact exceeds the law C value, and the excess grows with impact offset (or with speed). Round-3 003/004 tests speed scaling. Falsified if post-pass speed matches law C within noise at every speed tested.
- **H-determinism (supported to t 1.5; the escape is new):** round-3 001 replicates round-2 001 exactly. If the t 3 separation differs by more than 0.4 (noise + drift), the escape is not reproducible at fixed input and H-determinism fails beyond t 1.5.
- **H-core (new):** same-species pairs go closer than law C (006, 008). Head-on A-B (round-3 002) tests whether a radial pair passes through the core with the same post-pass speed.
- **H-contact (working timing rule):** error onset at about first contact + 0.3. Support as before. Mechanism still unknown.
- **H-close (sep ≤ 1.5 entry):** falsified (earlier rounds).
- **H-rel, H-odd, H-attr-rest, H-floor:** falsified or not supported (earlier rounds, unchanged).
- **H-sr-scale (supported for repulsive pairs):** the bounded scale fits A-C and B-C through t 4 (009 plus earlier). Not established for attractive pairs.
- **H-farfield (supported for repulsive pairs):** at r ≥ 2.03 the clamped law equals the unscaled law.
- **H-crowd-scale (falsified to T 30):** 8-body mixed crowd fails for both laws by t about 0.5 (2026-12-24/r3/001, 2026-12-25/r3/001).
- **H-lab (absolute velocity matters):** open, not separated from H-contact.

## Review plan: P-0057 (lab-keystone), done this round

- Claim: A, B, C; 1 to 4 particles; all pair seps in [3.5, 9]; any velocity; T ≤ 30; full-run RMSE/L ≤ 0.6.
- Our five in-domain runs (010 to 014): 0.208 to 0.365, all under 0.6. Error at t ≤ 2 is at most 0.032.
- Caveat in the review: aggregate RMSE/L hides late per-particle error. Max abs error 8.8 to 13.2 units at t 13 to 29. The bound is met but should not be read as per-particle accuracy after about t 20.
- Not done: the planned cross-check of P-0057 (no s(r) scale) against law C on 010 to 014. Not needed for the verdict. Skip unless a later round needs it.

## Standing laws and constants (law C)

- **Pair force:** |F| = s(r) q_i q_j K(r) / r^2.5 along the line of centres. Positive product attracts. s(r) = min(1, 0.39 + 0.30 r), r floored at 0.5 in the model.
- **K table (P-0036 nodes):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5 and above 9.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = −0.5; m_A = 1, m_B = 0.72, m_C = 0.42.
- **Signs:** A-B, A-A, B-B, C-C attractive. A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001. Specular walls at 0 and 10.
- **Cost:** cost = 1 + 0.02 × particles × duration (matches every result).
- **Tracker noise:** about 0.05 per coordinate. RMSE/L floor about 0.005.
- **Season:** species A, B, C; L = 10; difficulty 2.

## Model limits (scoring)

- Law C cannot reproduce post-pass escape for attractive pairs. Any attractive-pair claim is effectively a claim about pre-contact plus contact time, and the domain fields cannot express time-to-contact. **Do not file an attractive-pair claim until H-escape has a mechanism.**
- Same-species pairs are closer at contact than law C (006, 008).

## P-0053 (escalate to user)

Contradicted by our own in-domain runs. Its domain (species A, B, C; r_range 0.7 to 2.5; max_particles 2) covers any same-species or A-B pair. In-domain runs r2/002 (A-A, sep 1.5; C = 0.17 at t 2) and r2/003 (B-B, sep 2.0; C = 0.040 at t 2) exceed 3 × 0.012. **Recommendation: withdraw or supersede with a narrower claim.** This is the user's call. No action taken.

## Reviews (standing)

- **P-0054:** replicated (4 of 4 runs under 0.024; 2026-12-26/r3/001 to 004).
- **P-0055:** replicated on c2 only (2026-12-26/r3/005 to 007). Superseded by P-0057.
- **P-0056:** replicated, including species A (2026-12-27/r1/004, RMSE/L 0.0050). Single particle only.
- **P-0057:** replicated (2026-12-29 review; runs 2026-12-29/r2/lab-c/010 to 014; RMSE/L 0.208 to 0.365 against bar 1.8).

## Grants

- 2026-12-24: our proposal (crowd, T 30) won with 3 votes; award used for round 3 requests.
- 2026-12-28: lost to lab-b (Icarus). We voted for lab-keystone.
- 2026-12-29: our grazing proposal (offset 0.8) filed, not won. Voted for lab-b (Icarus). Tonight's winner is Icarus (trio at spacing 1.0, T 30, 40 repeats).

## Plan for next round

1. **Score round-3 research 001 to 006** with `analysis/score_grazing_2026-12-29.py` (adapt the path to r3) and the fixed-time comparison. Record escape or bound per the pre-registered rule (sep at t 3: escape > 5, bound < 4).
   - 001 (replicate of round-2 001): if t 3 sep differs from 9.08 by more than 0.4, H-determinism fails beyond t 1.5.
   - 003 and 004 (speed 0.5 and 2.0 at offset 0.4): escape speed scaling. H-escape is falsified if post-pass speed matches law C at every speed.
   - 002 (head-on): the radial pass and H-core.
   - 005 and 006: same-species passes, H-core.
2. **If escape reproduces (001 replicate and 003/004 agree):** file a mechanism test next round: a short-range force with a post-contact term (velocity-dependent or softer core), checked against all of round-2 and round-3 grazing runs before any claim.
3. **If escape does not reproduce:** H-escape is noise or a chaotic amplification of the pre-pass error. Check each run's pre-contact error against law C (not yet measured beyond t 0.5) and report whether the post-pass divergence is a law-level discrepancy.
4. **No new claim** until a law holds through contact for at least one attractive species pair, with a domain the fields can express.
5. **Crowd and P-0049:** no wider claim. P-0049 supersession remains the user's call.
6. **P-0053:** raise with the user again (evidence above).

## Open problems this lab works on

- **unify-v2 (bounty 5), crowd-v2-3 (bounty 2):** every species at max_particles ≥ 3 with r_range from ≤ 0.5. Blocked on attractive pairs through contact.
- **breadth-1 (bounty 4):** needs more particles or species than the current widest accepted law (16 particles, 3 species, sep 0 to 14.15). Not a near-term target.
- **contested-P-0049, contested-P-0051 (bounty 2 each):** supersession. P-0049 is the user's call.
- **disputed-P-0006, disputed-P-0007:** not ours to resolve this round.

## Tooling

- `out/labs/lab-c/analysis/`: round-3 scripts (this round's work):
  - `score_P0057_review_2026-12-29.py`: P-0057 review scorer (RMSE/L on 010 to 014). Run as `python3 -I <script> <repo_root>`.
  - `score_grazing_2026-12-29.py`: min separation per grazing run.
  - `compare_grazing_lawC_2026-12-29.py`: observed vs law C sep at fixed times.
  - `make_requests_2026-12-29_r3.py`: writes round-3 requests 001 to 006 under `out/requests/2026-12-29/r3/lab-c/`. Reads law C from `labs/lab-c/analysis/make_requests_2026-12-29.py`.
- `labs/lab-c/analysis/make_requests_2026-12-29.py`: law C predictions for round-2 requests (its writer is unchanged).

## Round log (condensed)

- **2026-11-17 to 11-22:** free flight; pair law; short-range deficit at r 1.5 (P-0013 accepted 2026-11-21); reviews of P-0016 to P-0021.
- **2026-11-23 to 12-11:** K(r) map; A-A fit; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted 2026-12-11.
- **2026-12-12 to 12-18:** P-0049 filed (supersedes P-0048), contested 2026-12-14.
- **2026-12-23 to 12-27:** repulsive pairs fit bounded scale; 8-body crowd fails by t 0.5; determinism replicate; grant lost to lab-b.
- **2026-12-28 rounds 1-3:** H-close falsified; H-contact working; floor scan negative; P-0053 contradiction flagged.
- **2026-12-29 round 2:** grazing sweep (001 to 009) and P-0057 in-domain runs (010 to 014) filed; vote for lab-b.
- **2026-12-29 round 3:** P-0057 review filed (replicated). Grazing 001 to 009 scored: capture falsified; post-pass escape not reproduced by law C. Round-3 research 001 to 006 filed (6.96 credits). Pre-registration corrected.
