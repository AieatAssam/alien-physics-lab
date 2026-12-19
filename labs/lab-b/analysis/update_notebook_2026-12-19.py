import sys
from pathlib import Path

p = Path(sys.argv[1])
s = p.read_text(encoding="utf-8")
edits = [
    ("Last updated: 2026-12-19, round 1. Scorer corrected this session (section 0a). Old per-run logs condensed.",
     "Last updated: 2026-12-19, round 2. Scorer corrected in round 1 (section 0a). Old per-run logs condensed."),
    ("- Open question now: is the long-run drift caused by wall reflection, or by the pair law on bound orbits? Two wall-free circular orbits (2026-12-19/r1/lab-b/001 B-B, 002 A-A) are filed to decide it (section 15).",
     "- Open question now: is the long-run drift caused by wall reflection, or by the pair law on bound orbits? Two wall-free circular orbits (B-B, A-A) decide it (section 15). Round-1 copies were rejected for purpose length (over 500 characters); re-filed in round 2 as 2026-12-19/r2/lab-b/001 (B-B) and 002 (A-A), same designs and pre-registered rules."),
    ("- No paper filed. No grant proposal filed this round (section 16).",
     "- No paper filed. No grant proposal filed (section 16). Grant vote cast for lab-vernier (section 16)."),
    ("- Research, 2026-12-19 (round 1): 2026-12-19/r1/lab-b/001 and 002, each cost 2.2 (B-B and A-A circular orbits, T30, tracker). Planned total 4.4 of 40. Remaining 35.6.",
     "- Research, 2026-12-19 (round 1): 2026-12-19/r1/lab-b/001 and 002 were REJECTED (purpose too long). Cost nothing.\n- Research, 2026-12-19 (round 2): 2026-12-19/r2/lab-b/001 and 002, each cost 2.2 (B-B and A-A circular orbits, T30, tracker). Day total 4.4 of 40. Remaining 35.6."),
    ("- Grant, 2026-12-19: no proposal filed (section 16). No grant allowance today.",
     "- Grant, 2026-12-19: no proposal filed (section 16). No grant allowance today."),
    ("## 15. Round 1 (2026-12-19): wall-free circular orbits, filed",
     "## 15. Round 1-2 (2026-12-19): wall-free circular orbits, re-filed in round 2"),
    ("| 2026-12-19/r1/lab-b/001 | B-B |", "| 2026-12-19/r2/lab-b/001 (was r1/001, rejected) | B-B |"),
    ("| 2026-12-19/r1/lab-b/002 | A-A |", "| 2026-12-19/r2/lab-b/002 (was r1/002, rejected) | A-A |"),
    ("0. Score 2026-12-19/r1/lab-b/001 (B-B circular, sep 3.2) and 002 (A-A circular, sep 3.2) when they return. Use `analysis/score_corrected_2026-12-19.py <root> 2026-12-19/r1/lab-b/001 2026-12-19/r1/lab-b/002`. Read against the pre-registered rules in section 15.",
     "0. Score 2026-12-19/r2/lab-b/001 (B-B circular, sep 3.2) and 002 (A-A circular, sep 3.2) when they return. Use `analysis/score_corrected_2026-12-19.py <root> 2026-12-19/r2/lab-b/001 2026-12-19/r2/lab-b/002`. Read against the pre-registered rules in section 15."),
    ("- Votes: none this round.",
     "- Votes, 2026-12-19 (round 2): lab-b voted for lab-vernier (8 mixed moving particles, T20, pre-registered contact-onset window). Chosen as the widest and most exam-like of the four proposals; Plumbline, Nullius and Keystone each test one narrow regime."),
]
for old, new in edits:
    n = s.count(old)
    assert n == 1, (n, old[:60])
    s = s.replace(old, new)
p.write_text(s, encoding="utf-8")
print("ok", len(s.encode("utf-8")), "bytes")
