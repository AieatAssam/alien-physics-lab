"""File round-3 two-body tests at rest (research account) for 2026-12-12.
Purpose: measure the mass structure (directed acceleration ratios) and the separation exponent for
each species pair at rest, T 1.5, tracker only. Pre-registered predictions:
 - Mass structure: |a_1|/|a_2| = m_2/m_1 with m_A 1.0, m_B 0.716, m_C 0.423 (from P-0015/P-0016/P-0021/P-0023 ratios).
 - Exponent: |a| scales as r^-2 (H2) against r^-2.5 (H25) across separations 1.5-2.5.
Usage: python3 -I file_twobody_2026-12-12.py <out root>
"""
import json, os, sys
OUT = sys.argv[1]
DATE, RND, LAB = "2026-12-12", "r3", "lab-vernier"
CX, CY = 5.0, 5.0
RUNS = [  # (species1, species2, separation, orientation)
    ("A", "C", 1.5, "h"), ("A", "C", 1.5, "v"), ("A", "C", 2.0, "h"), ("A", "C", 2.5, "v"),
    ("B", "C", 1.5, "v"), ("B", "C", 2.0, "h"), ("B", "C", 2.5, "h"),
    ("A", "B", 1.5, "v"), ("A", "B", 2.0, "h"), ("A", "B", 2.0, "v"),
    ("A", "A", 2.0, "h"), ("C", "C", 2.0, "h"), ("C", "C", 2.0, "v"), ("B", "B", 2.0, "h"),
]
manifest = []
for k, (s1, s2, sep, o) in enumerate(RUNS, start=1):
    if o == "h":
        p1, p2 = [CX - sep / 2, CY], [CX + sep / 2, CY]
    else:
        p1, p2 = [CX, CY - sep / 2], [CX, CY + sep / 2]
    rid = f"{DATE}/{RND}/{LAB}/{k:03d}"
    req = {
        "request_id": rid, "lab": LAB, "account": "research",
        "purpose": (f"Round-3 two-body at rest: {s1}-{s2}, separation {sep}, {'horizontal' if o=='h' else 'vertical'}, T 1.5. "
                    "Pre-registered: |a1|/|a2| = m2/m1 with m_A 1.0, m_B 0.716, m_C 0.423; |a| ~ r^-2 (H2) vs r^-2.5 (H25)."),
        "setup": {"particles": [
            {"species": s1, "pos": p1, "vel": [0.0, 0.0]},
            {"species": s2, "pos": p2, "vel": [0.0, 0.0]}],
            "duration": 1.5, "sample_dt": 0.01},
        "instruments": ["tracker"],
    }
    d = os.path.join(OUT, "requests", DATE, RND, LAB)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, f"{k:03d}.json"), "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")
    manifest.append((k, s1, s2, sep, o, 1 + 0.02 * 2 * 1.5))
print("filed", len(manifest), "requests; cost each", round(manifest[0][5], 3), "total", round(sum(m[5] for m in manifest), 3))
