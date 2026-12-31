"""File round-3 research requests for the 2.0-separation crowd (proposal lab-vernier, 2026-12-31).

Pre-registered design (see NOTEBOOK.md):
  001-003: identical copies of the proposal setup (repeat spread test).
  004:     same setup, particle 0 x-position + 1e-6 (perturbation test).
No model was used to choose any geometry (rule 26). Account: research.
Run as: python3 -I file_crowd20_2026-12-31.py <repo_root>
"""
import copy
import json
import os
import sys

root = sys.argv[1]
prop_path = os.path.join(root, "grants", "2026-12-31", "proposals", "lab-vernier.json")
with open(prop_path) as f:
    prop = json.load(f)

base = prop["setup"]
PURPOSE_TMPL = (
    "Round-3 research repeat of the 2026-12-31 grant proposal layout (lab-vernier): "
    "4 co-moving pairs at sep 2.0, centred (3,3),(7,3),(3,7),(7,7), tangential speed 0.07 about (5,5), "
    "8 mixed A/B/C, T 30, sample_dt 0.02, tracker. {variant} Tests whether post-contact divergence "
    "follows the first sub-1 pair approach. Measurement only, no bar. Geometry by hand, no model."
)

variants = {
    "001": ("Identical repeat 1 of 3.", base),
    "002": ("Identical repeat 2 of 3.", base),
    "003": ("Identical repeat 3 of 3.", base),
}
pert = copy.deepcopy(base)
pert["particles"][0]["pos"][0] = pert["particles"][0]["pos"][0] + 1e-6
variants["004"] = ("Perturbation run: particle 0 x offset by +1e-6, all else identical.", pert)

out_dir = os.path.join(root, "out", "requests", "2026-12-31", "r3", "lab-vernier")
os.makedirs(out_dir, exist_ok=True)
for nnn, (variant, setup) in sorted(variants.items()):
    purpose = PURPOSE_TMPL.format(variant=variant)
    assert len(purpose) <= 500, len(purpose)
    req = {
        "request_id": f"2026-12-31/r3/lab-vernier/{nnn}",
        "lab": "lab-vernier",
        "account": "research",
        "purpose": purpose,
        "setup": {
            "particles": setup["particles"],
            "duration": setup["duration"],
            "sample_dt": setup["sample_dt"],
        },
        "instruments": ["tracker"],
    }
    with open(os.path.join(out_dir, f"{nnn}.json"), "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")
    print("wrote", nnn, len(purpose))
