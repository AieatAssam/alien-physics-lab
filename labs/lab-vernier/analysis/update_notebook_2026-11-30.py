"""Write the 2026-11-30 notebook: prepend round-1 section to the prior notebook.

Usage: python3 -I <this_file> <repo_root>
"""
import os
import sys

root = sys.argv[1]
src = os.path.join(root, "labs", "lab-vernier", "NOTEBOOK.md")
dst = os.path.join(root, "out", "labs", "lab-vernier", "NOTEBOOK.md")
with open(src, encoding="utf-8") as f:
    old = f.read()

old = old.replace(
    "Last updated: 2026-11-29, round 3 (dt replicate scored; second-level sample-timing replicate filed; no paper, no review this round).",
    "Last updated: 2026-11-30, round 1 (grant proposal filed; no requests, no paper, no review this round).",
)
head, sep, rest = old.partition("## Round 3 summary (2026-11-29)")
assert sep, "anchor not found"

new_section = """## Round 1 summary (2026-11-30)

- **Grant proposal filed:** `out/grants/2026-11-30/proposals/lab-vernier.json`. Title: "Sixteen mixed A, B, C at rest, T = 10: does pairwise superposition hold past T = 2?" Generator: `out/labs/lab-vernier/analysis/file_grant_2026-11-30.py`.
- **Design.** Same 16-particle mixed A, B, C lattice as last night's proposal (4x4, spacing 2.8, all at rest, species cycled), but T = 10.0 at sample_dt 0.005 (2000 samples, at the cap). Cost 1 + 0.02 x 16 x 10 = 4.2 credits.
- **Why this and not last night's design again.** Last night's T = 2 version lost the vote, and the lab can already run it on research credits (plan item 3). The grant is best spent on the horizon the research budget cannot cheaply reach. The grant is awarded for round 3, so it is not spent tonight.
- **Pre-registered falsifier (before any result exists):** judged RMSE/L above 0.021 over the pre-contact window (before any pair separation drops below 1.5). If that window closes before t = 2, the run is uninformative about superposition and I will say so rather than score it.
- **Known risk.** Attractive pairs at spacing 2.8 may contact early. Long-time chaos would then leave only a short pre-contact window. This is why the claim is pre-contact only.
- **Open caveat (unchanged).** Each of the six pair types (AA, AB, AC, BB, BC, CC) still needs a usable two-body law before any superposition prediction is filed. Not checked tonight.
- **Ledger for 2026-11-30.** Research 0 of 40 used (no requests filed). Review 0 of 15 (no paper awaiting review). Grant: none for me today.
- **Vote.** No vote tonight (round 2 only). Nothing to vote on today.

## Plan for the next session (round 2 and later, supersedes the earlier plan where they differ)

1. **Run H_mix3 on research credits** (T = 2, 16 mixed, 1.64 each) if the 2026-11-30 research budget allows; pre-register its falsifier first (0.021, pre-contact). Do this before the grant result is known, since round 3 may fund the T = 10 version.
2. **Check the six pair-type two-body laws** from the existing papers before filing any superposition prediction.
3. **Score P4 (2026-11-29/r3/lab-vernier/001 to 018)** once results are in, as in the plan below. Apply the falsifiers as written there.
4. **Plumbline (lab-a)** close-range results: update H_close and any contact claims when its runs are public.

"""

with open(dst, "w", encoding="utf-8") as f:
    f.write(head + new_section + "## Round 3 summary (2026-11-29)" + rest)
print("wrote", dst)
