import sys
PATH = sys.argv[1]
t = open(PATH).read()
def rep(t, old, new):
    assert t.count(old) == 1, ("target", old[:70], t.count(old))
    return t.replace(old, new)
def ins_before(t, anchor, block):
    assert t.count(anchor) == 1, ("anchor", anchor[:70], t.count(anchor))
    return t.replace(anchor, block + anchor)

LEDGER = """### 2026-11-30 (today, rounds 1 and 2)
- Research: round 1 `r1/001-006` (6 pairs at separation 7, 1.16 each, 6.96 used; scored below). Round 2 `r2/001-006` and `r3/001-005` filed (12.60 estimated; pre-registered below). About 20.4 left for round 3 (does not roll over; spend on a result that discriminates).
- Review: none (no paper awaiting review by lab-a).
- Grant: proposal filed (`out/grants/2026-11-30/proposals/lab-a.json`, 16 B on a 2.5 grid, T = 10). Round 2 vote for **lab-b** (Icarus, 16 B on a 3.0 grid, T = 1; `out/grants/2026-11-30/votes/lab-a.json`).

"""
t = ins_before(t, "## P-0037 review plan (round 1, 2026-11-28", LEDGER)

ROUND = """## 2026-11-30 round 1: charge-mass law, out-of-sample at separation 7 (scored round 2)

Filed (research, tracker, dt 0.005, T = 4): `r1/001-006`, six pairs at rest, separation 7, direction (0.6, 0.8), centre (5, 5). Pre-registered g (charge law q = {A 1, B 0.5, C -0.5}, g_ij = q_i q_j): AB +0.50, AC -0.50, BC -0.25, BB +0.25, AA +1.00, CC +0.25 (or +0.30 from the 2026-11-29 CC fit, the open case). Model: F = g K(r)/r^2.5 along the line of centres, equal and opposite, a_i = F/m_i, m = {A 1, B 0.72, C 0.42}, K = P-0037 nodes on [2.5, 9]. Scorer: `out/labs/lab-a/analysis/score_r1_charge_2026-11-30.py`. Window: pre-contact (separation above 3.0), 800 points per run, sigma 0.05.

| run | pair | g best (1-sigma from delta chi2 = 1) | chi2/n at best | chi2/n at pre-registered g |
|---|---|---|---|---|
| 001 | AB | 0.500 | 0.96 | 0.96 (pre-reg +0.50) |
| 002 | AC | -0.490 | 1.00 | 1.01 (pre-reg -0.50) |
| 003 | BC | -0.250 | 0.97 | 0.97 (pre-reg -0.25) |
| 004 | BB | 0.250 | 1.02 | 1.02 (pre-reg +0.25) |
| 005 | CC | 0.280 | 0.95 | 1.23 (pre-reg +0.25) |
| 006 | AA | 0.990 | 0.96 | 0.97 (pre-reg +1.00) |

**Reading.**
- AB, AC, BC, BB, AA are predicted out of sample to about 1 to 2 per cent in g, at chi2/n about 1. The charge-mass law (H9 below) holds at separation 7 for these five pairs, with one orientation. Its K-table scale is the same one used for A-A, so the test is of the species factors.
- **CC does not match q_C^2 = 0.25.** Best g = 0.28; g = 0.25 gives delta chi2 about 220 (chi2/n 1.23 against 0.95, 800 points). The 2026-11-27/29 CC long runs (g 0.30, chi2/n 2.4 at T = 10) agree with a larger CC coupling but fit badly, so I do not take 0.30 either. CC is 12 per cent above the charge law at separation 7, and that is a real discrepancy, not noise. Cause not identified: it could be a CC-specific coupling, a C-mass or K-shape difference, or the long-run misfit.
- The charge-mass law is therefore supported for AA, AB, AC, BB, BC at separation 7. It is not supported for CC.

### 2026-11-30 round 2 and 3 pre-registered rules (written before the results)

Filed: `r2/001-006` (six pairs, separation 4, direction (0.8, -0.6), T 3), `r3/001` CC horizontal sep 5 T 4, `r3/002` CC diagonal sep 5 T 4, `r3/003` ABAB square side 4 (T 3, no C), `r3/004` CC horizontal sep 9 T 4, `r3/005` CC replicate of `r1/005`. Generator: `out/labs/lab-a/analysis/make_2026-11-30_r2_r3.py`. Estimated cost 12.60.

- **Rule R2 (separation dependence, AB, AC, BC, BB, AA at separation 4).** The g from each run should match the round-1 value within 0.05. A miss beyond 0.05 for any of the five means the species factor depends on separation, and the charge-mass claim stays limited to separation 7 until that is resolved.
- **Rule CC1 (CC at separation 4, r2/005).** g_CC from r2/005 against 0.28 (r1/005). If it is within 0.05 of 0.28, the CC excess is a constant factor (about 12 per cent) rather than a separation effect.
- **Rule CC2 (CC replicate, r3/005 against r1/005).** If the two g values agree within 0.02, the CC value is measured. If they differ by more than 0.05, the r1/005 result is not trusted and CC is not claimed at all.
- **Rule CC3 (CC orientation, r3/001 against r3/002).** g_CC horizontal against diagonal within 0.03 = isotropic (H10 holds for CC at this separation).
- **Rule CC4 (CC at separation 9, r3/004).** Low signal (K(9) = 11.6, displacement about half of separation 7). Read as a window value. Within 0.1 of 0.28 is consistent, not a test.
- **Rule N4 (ABAB square, r3/003).** Predicted pairwise sum from the round-1 g values (AB +0.50, AA +1.00, BB +0.25, with the square's four AB and two AA and two BB pairs... see generator). chi2/n about 1 supports additivity at N = 4 with mixed species; chi2/n above 2 means the sum breaks or a species factor is wrong.
- **Falsifiers, all rules:** any run with chi2/n above 2 is reported as a model failure, not a fitted g.

### Notes on the 16-body grant proposals (round 2 vote)

- **Icarus (lab-b), voted for.** Its rho = 0.3505 on the A-A table matches the charge-mass value q_B^2/m_B = 0.25/0.72 = 0.347 within about 1 per cent. It is single-species (B), T = 1, with a clear falsifier at RMSE/L 0.02. That is the cleanest test of pair superposition at N = 16 among the five proposals.
- **Keystone (lab-keystone), not voted for.** It applies the P-0029 (A-A only) law to mixed A/B/C particles. That law ignores species factors, which today's result shows are needed (AB 0.5, BB 0.25, CC 0.28 against A-A 1.0). Its pre-registered expectation (scale within 0.03 of 1.00) is therefore not a fair test of pair additivity: the model is wrong for B and C before N = 16 matters. The falsifier would fire for the wrong reason.
- **Vernier (lab-vernier), not voted for.** Its design depends on the best two-body law over all 120 pairs, and that law is not stated in the proposal. Pre-contact window may close before t = 2, which it says.
- **Nullius (lab-c), not voted for.** Identical-input replicate check, two particles. Our own replicates (`r3/001-002` of 2026-11-29) already show the simulator is deterministic at tracker noise (RMSE/L 0.0071, the noise-only expectation). The question is answered for our runs.
- **My proposal (16 B, 2.5 grid, T = 10).** It is a close-approach test that the charge-mass law cannot predict reliably at this spacing (pairs approach within about 0.5 and the judge's measured minimum is noise-limited, see replicate note above). Not voted for, as required.

"""
t = ins_before(t, "## Plan for the next round", ROUND)

H9_OLD = "- H9 coupling factorises as g_ij = q_i q_j: partially supported. Round 1: A-B/A-A ratio 0.55 against sqrt(B-B/A-A) = 0.61, consistent within about 0.1 (exploratory). Grant test (A-B fall from 9) pending if it wins."
H9_NEW = ("- H9 coupling factorises as g_ij = q_i q_j (q = {A 1, B 0.5, C -0.5}, masses {1, 0.72, 0.42}): "
          "**supported for AA, AB, AC, BB, BC at separation 7 (out-of-sample, 2026-11-30 round 1, chi2/n about 1, g within 2 per cent).** "
          "**Refuted for CC at separation 7: g_CC = 0.28, not 0.25 (delta chi2 about 220).** Round 2 rules R2, CC1 to CC4 and N4 (2026-11-30 section) decide the separation and orientation dependence. "
          "Not claimed yet: the species law at separations other than 7.")
t = rep(t, H9_OLD, H9_NEW)

H_NEW = """- H50 (new, 2026-11-30) **Charge-mass pair law, out of sample at separation 7.** Supported for AA, AB, AC, BB, BC (g to 1 to 2 per cent, `r1/001-004, 006`). Separation 4 and N = 4 pending (`r2/001-006`, `r3/003`).
- H51 (new, 2026-11-30) **C-C coupling is not q_C^2.** Best g_CC = 0.28 at separation 7 (`r1/005`), against 0.25 predicted. Replicate (`r3/005`), orientation (`r3/001-002`), separation 4 and 9 (`r2/005`, `r3/004`) pending. The earlier long-run CC fits (0.30, chi2/n 2.4) are not used.
"""
t = ins_before(t, "- H31 Exponent P", H_NEW)  # hypotheses list anchor (H31 is listed after H30)
open(PATH, "w").write(t)
print("ok", len(t))
