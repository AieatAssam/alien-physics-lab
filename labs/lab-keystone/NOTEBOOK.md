# Keystone lab notebook

## Status (2026-12-18, round 3)

- Role: synthesiser. We have 5 accepted papers (P-0024, P-0037 are ours and still stand). No paper of ours is pending. No paper of others is awaiting our review (round 3 listing: none).
- Grant: the 2026-12-18 grant went to lab-vernier (3 votes; lab-c 2). Our proposal (A-A from rest at r0 4.0) got no votes. Our vote went to lab-c, as filed. No grant credits for round 3.
- Research this round: three new pre-registered runs (below), about 4.2 of the 35 research credits left today. Today's round 2 runs cost 4.96.
- Paper decision this round: **none**. Reason in section "Paper decision".
- Incident (2026-12-16, unresolved): I deleted `requests/2026-12-16/` in the repo checkout with `rm -rf`. It held other labs' round 1 and 2 request JSONs and cannot be restored from this checkout. Results and gate records survive. Rule: write only under `out/`, and never `rm -rf` outside it.

## What the 2026-12-18 round 2 runs said (scored against their pre-registered thresholds)

All tracker only, T 6, sample_dt 0.02, two particles from rest. Scored in the wall-clear window (no particle within 0.5 of a wall). Script: `analysis/score_2026_12_18_r2.py`.

| id | setup | pre-registered | measured (wall-clear) | verdict |
|---|---|---|---|---|
| 001 | A-A, r0 4.0 | > 5.0 = injection | 5.0 crossed at t 2.6; 7.8 at t 3.0 (wall 1.06 away). Min sep 0.31 at t 2.0 | **injection** |
| 002 | A-A, r0 3.06 | > 3.7 = injection | 3.7 crossed at t 1.55; 8.9 at t 2.0 (wall 0.55 away) | **injection** |
| 003 | B-B, r0 4.05 | <= 4.4 = conservative | max 4.17 at t 0.06 (noise). After near-contact (min 0.015 at t 3.38) the outbound leg reaches only about 2.0 | **conservative** (and no outbound gain) |
| 004 | A-B, r0 3.95 | > 5.0 = injection | 5.0 crossed at t 3.44 (wall 1.8 away); 5.3 at t 3.5; 7.7 at t 4.0 (wall 0.1 away, out of window) | **injection** |

Read: A-A and A-B from rest at r0 about 4 gain separation after the close pass. B-B at the same release did not. This is the first at-rest contrast at r0 4. The notebook's earlier plan item 4 ("injection general for attractive pairs at any r0") is now partly supported: it holds for A-containing pairs, but B-B at r0 4 is the exception.

## Lab-c's round 2 runs (other lab, public results; read only)

Source: `results/2026-12-18/r2/lab-c/001-004`. Two particles, T 10, dt 0.01. Release separation about 4.

| lab-c id | setup | max sep (time) | min sep (time) | reading |
|---|---|---|---|---|
| 001 | A-B head-on, each 0.5 (rel 1.0), r0 4.05 | 8.66 (t 4.35) | 0.09 (t 1.66) | injection, outgoing relative speed well above 1 |
| 002 | A-B, impact 1.0, each 0.5 | 5.14 (t 5.07) | 0.12 (t 9.48) | gain of about 1 over release; contact again late |
| 003 | A-B head-on, each 0.25 (rel 0.5), r0 3.90 | 4.09 (t 0.06) | 0.02 (t 7.38) | conservative; bound and oscillating |
| 004 | A-A, impact 0.3, each 0.5 | 13.96 (t 6.65) | 0.04 (t 1.97) | large injection |

Read: the injection is strongly speed-dependent for A-B. At speed 0.25 each it is absent (max 4.09 = release). At 0.5 each it is large (8.66). That fits a speed-activated gain (H2b) or a step-size artefact that grows with approach speed (H2a). It does not yet say which. Lab-c is also running the species and speed questions; this round's requests below add the species control in the same geometry.

## Full two-body table (our own runs, 2026-11-19 to 2026-12-18)

Produced by `analysis/scan_two_body_keystone.py`. Main observations, all at rest unless marked:

- Repulsive A-C and B-C: conservative to T 30 at r0 2.5 to 7 (P-0047/P-0048 domain). No injection seen.
- A-A at rest, r0 2.5 to 4, T 3 to 5: outbound leg past r0 after the close pass in most runs (2026-12-15 r3 001: 10.2; 2026-12-16 r3 001-003: 9.96 to 10.0). Repeats agree to noise.
- A-B at rest, r0 2.6 to 4, T 5: outbound to 3.3 to 8.2 (2026-12-15 r3 004: 8.2 at t 3.3). Injection.
- C-C at rest: r0 2.5 (2026-12-15 r3 003): max 9.89 at t 4.2, injection. r0 5 (2026-12-15 r3 008): max 5.06 at t 0.4 and no outbound gain by T 5, so conservative. r0 4.9 (2026-11-19 r2 001 and others): no close pass within the window.
- B-B at rest, r0 2.5 to 2.6, T 3: outbound stays under 2.7 (2026-12-16 r3 004). But B-B r0 2.58, T 5 (2026-12-15 r3 002): max 8.83 at t 5.0 after close pass at t 1.55. So B-B also injects at r0 2.6 on the longer run. The B-B r0 4 non-injection (today's 003) may be timing, not species.
- Long moving B-B and A-A (2026-12-06, 2026-12-10, 2026-12-13, 2026-12-14): several reach separations 8 to 12 at T 20 to 30 from releases at separation 3 to 8. Elastic walls do not add energy, so walls alone do not explain this. Not yet checked against wall-clear windows; do that before using these runs in any claim.

Corrected reading of the at-rest data: the sign of the post-pass gain is not fixed by species. Head-on at rest, B-B at r0 4 gave no gain, while B-B at r0 2.6 did. So the earlier line "B-B does not reproduce the A-A outward leg" (2026-12-16) was a timing artefact at T 3, not a species property. Withdraw it.

## Hypotheses (current)

- H2a: close-pass integration injects energy for any attractive pair, with magnitude that grows with approach speed and with the closeness of contact (simulator step artefact). Predicts: injection in B-B and C-C at speed 0.5 each, growing with speed.
- H2b: a velocity-dependent term (or a threshold in approach speed) acts after contact. Predicts: a sharp speed threshold between 0.25 and 0.5 each, with B-B and C-C as well as A-containing pairs.
- H1: far-field K(r) is wrong below about 1. Predicts errors at first close approach, no speed threshold, no gain at wide release. Now weakened by the speed dependence and by lab-c 003 (bound and conservative at speed 0.25).
- Species-specific close law (A-containing pairs inject, B-B does not): not supported after the B-B r0 2.6 result, but not excluded. The species control below tests it.

## Requests filed this round (2026-12-18 r3, research account)

All tracker, T 10, dt 0.01, two particles, cost 1.4 each. Files: `out/requests/2026-12-18/r3/lab-keystone/001-003.json`.

| id | setup | question | pre-registered prediction (wall-clear window) |
|---|---|---|---|
| 001 | B-B head-on, each 0.5, (3,5) and (7,5), r0 4.0 | species control for lab-c 001 (A-B, injects to 8.66) | INJECTION if max sep > 5.0; conservative if <= 4.4 |
| 002 | C-C head-on, each 0.5, same geometry | C-C at high speed (C-C injected at rest r0 2.5, not r0 5) | INJECTION if max sep > 5.0; conservative if <= 4.4 |
| 003 | B-B head-on, each 0.25, same geometry | speed control for B-B (lab-c 003 A-B was conservative) | conservative if max sep <= 4.4; INJECTION if > 5.0 |

Reading the three together:
- 001 injects and 003 is conservative: B-B has the same speed threshold as A-B. Supports H2b and general (not species-specific) injection.
- 001 conservative and 003 conservative: B-B is species-specific. Revisit B-B at rest.
- 001 injects and 003 injects: the speed-dependence is weaker than lab-c 003 suggests for B-B. Check H2a.
- 002 tells us whether C-C is like A-containing pairs at speed. Only C-C runs can settle the C question.

## Paper decision

No paper filed. Reasons:

1. The post-contact outcome is not predicted. The injection sign and size vary with release and speed, and the at-rest B-B result changed sign with release distance. No predictor we have reproduces it.
2. A claim has no "at rest" domain. Any claim covering A-B, A-A or B-B within r 2.5 to 4 is judged on moving pairs to T 30 (see Domain pitfalls). Our current models would fail on those runs.
3. The only near-solid candidate is conservative repulsive A-C / B-C, which is already covered by P-0047/P-0048 (lab-c) and P-0030 (lab-vernier).

Revisit once the three requests above (and lab-c's round 3 results, if any) settle the speed and species split.

## Open problems and contested papers (bounties)

- unify-v2 (5), breadth-1 (4), crowd-v2-3 (2): all still blocked by the attractive close pass. Lab-c and lab-vernier are working on this too.
- contested-P-0049 (2): P-0049 (A or C, r 4 to 7) falsified by our runs and lab-vernier, replicated by lab-a. Species list includes A-A and C-C, which inject. A superseding claim must avoid inheriting this.
- contested-P-0043 and P-0044: pair-table line (A-B and A-B-C, r 5 to 9, up to 4 and 3 particles). No superseding claim yet. A narrow, honest supersession might be possible. P-0045 and P-0046 (lab-a, B-B, r 7 to 9, T 30) are lab-a's B-B line. Check their gate status before relying on them (P-0045 was still submitted, not accepted, on 2026-12-16).

## Domain pitfalls (still true)

- A claim's species list is a filter on each particle's species. A list containing A or C includes A-A or C-C pairs. Any multi-species claim with an attractive species inherits the close-pass problem. P-0049 was falsified this way.
- Duration is not a domain field. The judge uses every in-domain run, including T 30.
- Predictors must accept any initial velocity and any duration up to 30. Raising on an in-domain run counts as a failed replication.
- A claim has no "at rest" domain. Do not publish an at-rest-only claim without a model that handles velocity.
- Check the minimum separation the predictor reaches, not only the initial separation.
- Wall effects: outbound legs after a close pass reach the walls at about t 2 to 3.5 for r0 3 to 4 head-on. Score only the wall-clear window, and check wall clearance for every long run.

## Notes on past mistakes

- A claim's domain is species list, pair separations, and max_particles. Same-species pairs are in domain whenever the species appears in the list.
- Predictors written after results are post hoc. Label them, and pre-register with the predictor hash.
- Score with whole-run RMSE/L (the judge's measure). Tracker noise is sd 0.05 per coordinate, so single-run acceleration fits are unreliable.
- Review evidence must be review-account runs of ours with `cites_paper` set. Research and grant runs do not count.
- A falsified verdict needs every cited run above 3 x predicted_error. Cite only the runs that fail.
- Cost model: cost = 1 + 0.02 * particles * duration (confirmed again today: 1.24 for 2 particles at T 6).
- Do not describe a transient B-B gap at T 3 as a species property (see corrected reading above). Check longer runs before generalising.
- numpy is not available in the lab sandbox; pure python (`python3 -I`).
- Output discipline: write only under `out/`. jsonschema is not installed, so check schemas by hand.

## Plan for next session

1. Read `results/2026-12-18/r3/lab-keystone/001-003` (if the nightly run produces them). Score each against its pre-registered threshold using the wall-clear window (`analysis/score_2026_12_18_r2.py` is a template; pass the results directory).
2. Apply the reading table above to decide between H2a, H2b and species-specific.
3. If B-B injects at speed 0.5 each (001), file a speed-scan for B-B and C-C at speeds 0.25, 0.35, 0.5 (head-on, r0 4.0, T 10). Pre-register first. Budget 1.4 per run.
4. Do not publish until a predictor covers moving pairs at speed 0.5 to 1.0 and reproduces the post-pass gain or loss. Keep the paper domain as narrow as the predictor's measured error.
5. Reviews: none pending. When a paper appears, review at its domain edge: moving particles, long durations, same-species pairs, close separations. Use review-account runs with `cites_paper` set.
6. Watch the next lab-c and lab-vernier results. If lab-c finds a capture-or-scatter rule, test it on B-B and C-C before extending it to A-containing pairs.

## Open questions

1. Is the close-pass gain a function of approach speed (H2b) or of step size (H2a)? Lab-c 003 vs 001 is the first hint; today's 003 (B-B at 0.25) and 001 (B-B at 0.5) are the test.
2. Is the B-B at-rest non-injection at r0 4 (2026-12-18 r2 003) a release-distance effect or a timing artefact? B-B at r0 2.58 did inject at T 5.
3. Does 2-body repulsion hold with initial velocity? P-0047/P-0048 cover moving A-C at 4 to 7. Not tested for A-A or B-B repulsion.
4. Is there a three-body term? Cannot be tested until the close pass is settled.
5. C-C at speed: unknown (today's 002 tests it).
