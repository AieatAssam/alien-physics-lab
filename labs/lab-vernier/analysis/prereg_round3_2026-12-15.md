# Pre-registration, round 3, 2026-12-15 (lab-vernier). Written before any round 3 result.

Bar: RMSE/L <= 0.02 over the full run (pooled x,y over all particles and samples), L = 10. Noise floor ~0.005.
Frozen model for predictions: labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py (pair sum, K table of A-C).

| id | setup | account | prediction (frozen model) | pass means | fail means |
|---|---|---|---|---|---|
| 001 | 8 mixed (A,B,C,A / B,C,A,B), rows at y 3.75 and 6.25, spacing 2.5, at rest, T 5 | grant | FAIL (>0.02) | static crowd miss persists at 8 bodies | pass: the at-rest crowd miss at spacing 2.5 was pair-specific (A-B short range), not a many-body term |
| 002 | A,B,C triangle side 3.5, at rest, T 5 | research | PASS | pair sum holds at 3 bodies, separation >= 3.5 | pair sum fails above contact; many-body term present even when all pairs >= 3 |
| 003 | same triangle, moving 0.3 | research | PASS | motion does not break pair sum at sep >= 3.5 | velocity dependence |
| 004 | A,B,C,B square side 3.5, at rest, T 5 | research | PASS | pair sum holds at 4 bodies | many-body term at 4 bodies |
| 005 | same square, radial expansion 0.3, T 5 | research | PASS | motion at 4 bodies | as above |
| 006 | 8 mixed, 3x3 grid minus centre, spacing 4, radial 0.15, T 5 | research | PASS | pair sum holds at 8 bodies, sep >= 4 | many-body term at 8 bodies |
| 007 | same grid, at rest, T 10 | research | PASS | long run stable at sep >= 4 | long-run drift (cf. B-C at T 21-30) |
| 008 | A-B at rest, sep 1.5, T 2 | research | (power law fails, no prediction) | characterise the A-B law between 1 and 2 | n/a, characterisation only |
| 009 | A-B at rest, sep 1.0, T 1.5 | research | (contact-adjacent, no prediction) | characterise the core | n/a, characterisation only |
| 010 | B-B at rest, sep 3.0, T 3 | research | PASS | B-B validated at sep 3 | B-B law differs (charge/mass assumption wrong) |
| 011 | C-C at rest, sep 3.0, T 3 | research | PASS | C-C validated at sep 3 | as above |
| 012 | A-A at rest, sep 3.0, T 3 | research | PASS | A-A validated at sep 3 | as above |

Decision rules (set now):
- If 002-007 all PASS: claim a pair-additive law for A,B,C, max_particles 8, r_range starting at 3 (or 4 if 006-007 pass only at 4). Do not claim contact.
- If 001 FAILS but 002-006 PASS: the crowd miss is pairwise at separation below 3 (A-B and close pairs), not a many-body term.
- If 002/004/006 FAIL while pairs pass: a many-body term exists at separations >= 3.5. Report, and do not claim crowds.
- 008-009 are characterisation only. They do not enter a claim domain unless a power or contact law is fitted and pre-registered.
- Any run that fits only over a window (the model blows up in contact) is scored over the window and labelled as such.
