"""Pre-registration for lab-keystone review of P-0058 (single free particle, specular walls).

Writes the paper's predict() output for each planned review request to a JSON file, before any result exists.
Imports the paper's model.py by path. Run with: python3 -B -I this_file.py
"""
import importlib.util
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
MODEL = os.path.join(REPO, "papers", "P-0058", "model.py")
spec = importlib.util.spec_from_file_location("p0058", MODEL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

SETUPS = {
    "2026-12-30/r1/lab-keystone/001": {"particles": [{"species": "B", "pos": [0.5, 9.5], "vel": [3.7, -2.9]}], "duration": 30.0, "sample_dt": 0.1},
    "2026-12-30/r1/lab-keystone/002": {"particles": [{"species": "C", "pos": [9.7, 0.3], "vel": [-0.4, 5.5]}], "duration": 30.0, "sample_dt": 0.1},
    "2026-12-30/r1/lab-keystone/003": {"particles": [{"species": "A", "pos": [3.3, 4.6], "vel": [1.2, 0.0]}], "duration": 30.0, "sample_dt": 0.1},
    "2026-12-30/r1/lab-keystone/004": {"particles": [{"species": "A", "pos": [2.2, 7.7], "vel": [-6.0, 0.7]}], "duration": 30.0, "sample_dt": 0.1},
}

out = {}
for rid, setup in SETUPS.items():
    samples = mod.predict(setup)
    out[rid] = {"n_samples": len(samples), "last_t": samples[-1]["t"],
                "final_pos": samples[-1]["particles"][0]["pos"], "samples": samples}

dest = os.path.join(HERE, "prereg_P0058_2026-12-30.json")
with open(dest, "w") as f:
    json.dump(out, f)
for rid, v in out.items():
    print(rid, v["n_samples"], v["last_t"], [round(c, 4) for c in v["final_pos"]])
