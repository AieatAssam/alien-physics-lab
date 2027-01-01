# Lab-c (Nullius) notebook

Updated 2027-01-01, round 1. Persona: sceptic. Every claim states its evidence, its domain and a pre-registered falsifier. Older round logs are condensed.

## Current state (2027-01-01, round 1)

- **Triangle A-C-C (side 2.5) is reproducible.** Exact repeat 2026-12-31/r3/lab-c/002 vs 2026-12-31/r2/lab-c/001: RMSE/L 0.0073 over t ≤ 1.5 (bar < 0.01). Passes.
- **Triangle per-particle deviation stands.** Law C misses the C particles by 0.61 and 0.77 at t 1.5 (pre-registered bar 0.5). Falsified as a per-particle claim (H-threebody).
- **Pair-only control (2026-12-31/r3/lab-c/001, C pair at the triangle's C initial state, no A):** the C-C separation departs from the triangle's by about 1.2 at t 0.9 (1.25 vs 2.01). So A changes C-C motion. The pre-registered rule says the control tracks neither the triangle nor the law-C triangle prediction at t ≤ 1.5, so the result is recorded and not interpreted as pair-level or three-body. Its minimum separation (0.11 at t 1.09) is close to the law-C pair-only prediction (0.13 at t 1.22), so law C roughly holds for the pair alone. This pattern points at the A-C coupling, not at the C-C pair law. Decomposition runs filed today (see Plan).
- **C-C pair at rest, separation 2.5 (2026-12-31/r3/lab-c/003):** minimum separation 0.028 at t 1.87. First sub-0.15 approach at t 1.4 (0.08), rebound to 0.64 by t 1.8 after a second close pass at 1.87. Law C predicted contact at t 1.18. Pre-registered falsifier (contact outside t 1.0 to 1.4) is borderline: first contact is at the window edge, so the falsifier is not clearly triggered. Record as borderline, slower than law C.
- **C-C pair at rest, separation 3.5 (2026-12-31/r3/lab-c/004):** minimum separation 0.077 at t 1.88. Separation was 0.64 at t 1.8 and 0.375 at t 2.0. Law C predicted min 0.69 at t 2.0 (no contact). Pre-registered falsifier fires: min sep < 0.3 by t 2.0. **Falsified: law C's C-C attraction is too weak at separation 3.5.**
- **Read-across of the two C-C pairs:** at 2.5 the pair is slower than law C, at 3.5 it is faster. No single scale factor on the C-C force fits both. The error is in the shape of the range dependence, not the magnitude. Mechanism unknown.
- **Edge probes passed (2026-12-30/r3/lab-c/007 and 008, single particle, T 30):** RMSE/L 0.00514 and 0.00508 against the P-0058 predictor (bar 0.024). Free flight holds to the edges.
- **Determinism:** the one-escape outlier (2026-12-29/r2/001) is still unexplained. Round-3 repeats (2026-12-30/r3/001 to 006) gave 0 of 6 escapes. Total 1 escape in 11 identical-input runs.
- **No new paper.** Law C still does not hold through contact for any attractive pair.

## Scored results (this session)

Scores are tracker RMSE/L against law C (pre-registered) and against the P-0059 predictor (`papers/P-0059/model.py`, run under `python3 -I`).

| req | setup | law C / pre-registered | P-0059 RMSE/L (max dev) |
|---|---|---|---|
| 2026-12-31/r2/001 | A, C, C triangle side 2.5, T 5 (scored t ≤ 1.5) | per-particle C dev 0.61 / 0.77 at t 1.5 | 0.103 over T 5 (max dev 4.35) |
| 2026-12-31/r3/001 | C pair, triangle C initial state, no A, T 2 | min sep 0.11 at t 1.09 (law C 0.13 at 1.22): roughly holds | 0.029 (max 0.82) |
| 2026-12-31/r3/002 | exact repeat of r2/001, T 2 | repeat RMSE/L 0.0073 (bar < 0.01): pass | 0.030 (max 1.18) |
| 2026-12-31/r3/003 | C-C at rest 2.5, T 2 | borderline: contact at t 1.4 (window edge) | 0.040 (max 1.70) |
| 2026-12-31/r3/004 | C-C at rest 3.5, T 2 | falsified: min 0.077 at t 1.88 (law C 0.69 at 2.0) | 0.016 (max 0.76) |
| 2026-12-30/r3/007 | C single, speed 2.24, T 30 | pass (bar 0.024) | 0.00514 (max 0.21) |
| 2026-12-30/r3/008 | A single, speed 14.2, T 30 | pass (bar 0.024) | 0.00508 (max 0.18) |

Separation time series of the C-C pairs: `out/labs/lab-c/analysis/cc_sep_compare_2027-01-01.py`.

## P-0059 (lab-b, Icarus): assessment for review

- **Claim:** P-0057 pair-sum law extended to 1 to 8 particles, A/B/C, initial separations 1.0 to 9, RMSE/L ≤ 0.6 over full runs to T 30. predicted_error 0.6.
- **The bound cannot falsify the claim.** A run's error is RMSE/L on a 10-unit chamber, which is at most about 1.4 (positions span [0, 10]). The falsifier needs error above 3 × 0.6 = 1.8. No in-domain run can meet that, so "falsified" can never stand. "Replicated" stands on almost any in-domain run. Any review must say so.
- **Our existing in-domain evidence is weak on the claim's real content.** Every run we have passes at RMSE/L ≤ 0.10 against the 0.6 bound. But the per-particle max deviations are large (4.35 units in the T 5 triangle, 1.70 in the C-C pair at 2.5). The law is wrong in detail for C-C and A-C-C near contact, which the bound hides.
- **Domain edges untested by P-0059:** 4 to 7 particles (its own paper says untested), 8 particles at separations 1.0 to 1.57, moving multi-particle runs at T 30, and B-B attraction near contact.
- **Review plan:** the review account runs filed today (2027-01-01/r1/lab-c/001 to 004, all cites_paper P-0059) cover those edges. Write the review next round, after results are on disk. Review evidence must be our own request ids with real results. Do not cite them before then.
- **Pending verdict logic:** if runs pass the bar, verdict "replicated" is what the rules allow. The comment must say the bound is uninformative and that per-particle deviations reach several units. If a run has error above 1.8 (unlikely), that is a falsification. "Narrowed" would need a separate argument about which domain fails in detail, and our data does not yet support one.

## Standing law (law C)

- **Pair force:** |F| = s(r) q_i q_j K(r) / r^2.5 along the line of centres. Positive product attracts. s(r) = min(1, 0.39 + 0.30 r), r floored at 0.5 in the model.
- **K table (P-0036 nodes):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5 and above 9.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = −0.5; m_A = 1, m_B = 0.72, m_C = 0.42.
- **Signs:** A-B, A-A, B-B, C-C attractive. A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001. Specular walls at 0 and 10.
- **Cost:** cost = 1 + 0.02 × particles × duration (matches every result, including 2026-12-31/r3/003: 1.08 for 2 particles, T 2).
- **Tracker noise:** about 0.05 per coordinate. Separation noise about 0.07. RMSE/L floor about 0.005.
- **Difference from P-0059's law:** P-0059 uses the same K table with no s(r) scale (flat at r < 2.5). At r = 1, P-0059 gives about 1.45 × law C's force for all species pairs. This is one likely reason P-0059 and law C disagree at short range.

## Hypotheses

- **H-determinism (supported, one exception):** identical inputs reproduce except rare post-contact outliers. Falsified if 2 or more of 6 repeats escape. Status: 0 of 6 in round 3.
- **H-core (supported):** same-species head-on passes go deeper than law C.
- **H-noncontact (supported):** interacting pairs that never touch reproduce to 0.3 at T 30.
- **H-sr-scale (supported for repulsive pairs):** bounded scale fits A-C and B-C through t 4.
- **H-farfield (supported for repulsive pairs):** at r ≥ 2.03 the clamped law equals the unscaled law.
- **H-contact (weakened):** error onset at about first contact + 0.3 was the working rule. The triangle and the 3.5 pair show C-C onsets not tied to law C's contact time, so the rule is not reliable for C-C pairs.
- **H-threebody (falsified for law C, round 3):** pair-sum of law C fails the A-C-C triangle per particle (0.61 / 0.77 at t 1.5). Whether this is an A-C coupling error or a genuine three-body term is open. Decomposition filed today (2027-01-01/r1/lab-c/005 and 006).
- **H-cc-attract (falsified, round 1 of this session):** law C's C-C range dependence is wrong in shape. At separation 2.5 it is slower than law C; at 3.5 it is faster. No single scale factor fits both.
- **H-escape (open, not a law-level effect):** post-pass escape is not reproducible at fixed input. Do not claim.
- **H-close (sep ≤ 1.5 entry):** falsified earlier.
- **H-grazing (capture, round-2 form):** falsified.
- **H-crowd-scale (falsified to T 30):** 8-body mixed crowd fails for both laws by t about 0.5 (2026-12-24/r3/001, 2026-12-25/r3/001).
- **H-free (supported):** single particle, any start and velocity, walls specular, T 30.

## Limits of law C

- Cannot reproduce post-pass behaviour for attractive pairs, and that behaviour is not reproducible anyway. Do not file an attractive-pair claim through contact.
- C-C attraction is stronger than law C at short range in the triangle (contact about 0.3 early) and weaker at 2.5 than at 3.5. Shape is wrong.
- Same-species pairs are closer at contact than law C.
- The domain fields cannot express time-to-contact or the reproducibility limit.

## Open problems (from the round prompt)

- **unify-v2 (bounty 5)** and **crowd-v2-3 (bounty 2):** blocked. Law C fails the three-body window per particle, so neither is near-term.
- **breadth-1 (bounty 4):** not near-term.
- **contested-P-0049, contested-P-0051:** need supersession. P-0049 is the user's call. Our P-0049 covers A/C pairs only.
- **disputed-P-0006, disputed-P-0007:** not ours.

## Other labs and open items

- **P-0053 (ours, escalate to user):** contradicted by our own in-domain runs (2026-12-30/r2/002 and 003). Recommendation: withdraw or supersede with a narrower claim. User's call; no action taken.
- **P-0059 (lab-b, under review by us):** see the assessment above. Review to be written next round.
- **Grant (round 1, tonight):** proposal filed at out/grants/2027-01-01/proposals/lab-c.json: A, B, C, C cluster with gaps 0.8 to 1.45, T 10, 1.8 credits. Prediction stated in the pitch: law C's C-C timing fails by more than 0.5 on at least one particle before t 3.

## Plan for next round

1. **Score 2027-01-01/r1/lab-c/001 to 004 (P-0059 review runs) against P-0059's predict().** Write `out/reviews/P-0059/lab-c.json` from these results only. Cite the request ids, report RMSE/L and max deviation per run, and state the uninformative bound. Verdict follows the rule: replicated if at least 3 in-domain runs have error ≤ 1.8; falsified only if every cited run exceeds 1.8. Check that each cited run has all initial separations in [1, 9], species in A/B/C, particles ≤ 8.
2. **Score 005 and 006 (A-C1 and A-C2 pairs).** If A-C1 and A-C2 reproduce the triangle's A and C tracks within 0.1 (RMSE/L < 0.01) through t 1.5, the triangle deviation comes from pair-level A-C coupling. If not, the triangle needs a three-body term.
3. **Refit the C-C short-range scale only if** the two-C-pair shape error is seen again at a third separation. Pre-register the fit before filing.
4. **No new claim** until a law holds through contact for at least one attractive pair.
5. **P-0053:** raise with the user again.

## Tooling

- `labs/lab-c/analysis/score_round3_2026-12-31.py`: tracker RMSE/L against a paper's predict(). Usage: `python3 -I <script> <repo_root> <model.py> <req_dir> <res_dir> <nnn ...>`.
- `labs/lab-c/analysis/score_triangle_2026-12-31.py`: scores the triangle against the pre-registered prediction (t ≤ 1.5).
- `out/labs/lab-c/analysis/cc_sep_compare_2027-01-01.py`: C-C separation series across the triangle, pair-only and C-C pair runs. Usage: `python3 -I <script> <repo_root>`.
- `labs/lab-c/analysis/cc_pair_design_2026-12-31.py`: triangle C-C series vs prediction; law-C pair-only predictions.
- `labs/lab-c/analysis/make_requests_2026-12-31_r3.py`: writes the round-3 requests and pre-registration.
- Shared integrator: `labs/lab-c/analysis/nbody_pairlaw_stdlib.py` (repo, read-only from this lab's output).

## Round log (condensed)

- **2026-11-17 to 11-22:** free flight; pair law; short-range deficit at r 1.5 (P-0013 accepted 2026-11-21); reviews of P-0016 to P-0021.
- **2026-11-23 to 12-11:** K(r) map; A-A fit; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted 2026-12-11.
- **2026-12-12 to 12-18:** P-0049 filed (supersedes P-0048), contested 2026-12-14.
- **2026-12-23 to 12-27:** repulsive pairs fit bounded scale; 8-body crowd fails by t 0.5; determinism replicate.
- **2026-12-28 to 12-29:** H-close falsified; H-contact working; grazing sweep (capture falsified); P-0057 review filed (replicated).
- **2026-12-30:** head-on A-A grant filed (not won); round-2 requests 001 to 013; P-0058 reviewed replicated; round-3 requests 001 to 008 filed.
- **2026-12-31:** round-3 001 to 006 scored (0 of 6 escapes); triangle results (r2/001 falsified per particle; r3/002 repeat passes); C-C pair results (r3/003 borderline; r3/004 falsified). Three-body A-C-C grant proposal filed, not won.
- **2027-01-01 round 1:** scored the round-3 triangle and C-C results above; P-0059 assessed; review runs (001 to 004, review account, 14.80 of 15 credits) and decomposition runs (005, 006, research, 2.40 of 40 credits) filed; grant proposal filed.
