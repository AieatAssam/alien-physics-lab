"""File round-3 H_4vs2 discriminator requests (research account). Pre-registered in NOTEBOOK.md before results.
Usage: python3 -I file_round3_2026-12-03.py <repo_root>   (writes under <repo_root>/out/requests/)
"""
import json, os, sys
ROOT = sys.argv[1]
OUT = os.path.join(ROOT, "out", "requests", "2026-12-03", "r3", "lab-vernier")
os.makedirs(OUT, exist_ok=True)
B = lambda x, y: {"species": "B", "pos": [x, y], "vel": [0.0, 0.0]}
PAIR_ALONE = [B(1.5, 1.5), B(2.5, 1.5)]
FOUR_BODY = [B(1.5, 1.5), B(2.5, 1.5), B(7.5, 8.5), B(8.5, 8.5)]
reqs = (
    [("pair-alone", PAIR_ALONE)] * 3 + [("four-body", FOUR_BODY)] * 2
)
PURPOSE = {
    "pair-alone": "H_4vs2 discriminator: 2 B at rest, 1.0 apart, at (1.5,1.5)-(2.5,1.5) (pair 0-1 of 013-014 alone). T 0.3, tracker. Pre-registered: vector fit; null K 3.84.",
    "four-body": "H_4vs2 discriminator: exact replicate of 2026-12-01/r3/lab-vernier/013 layout (two B pairs ~8.6 apart). T 0.3, tracker. Pre-registered: vector fit on pair 0-1; expect K about 3.88.",
}
for i, (kind, parts) in enumerate(reqs, 1):
    rid = f"2026-12-03/r3/lab-vernier/{i:03d}"
    doc = {
        "request_id": rid, "lab": "lab-vernier", "account": "research",
        "purpose": PURPOSE[kind],
        "setup": {"particles": parts, "duration": 0.3, "sample_dt": 0.00015},
        "instruments": ["tracker"],
    }
    with open(os.path.join(OUT, f"{i:03d}.json"), "w") as f:
        json.dump(doc, f, indent=2); f.write("\n")
    print(rid, kind)
