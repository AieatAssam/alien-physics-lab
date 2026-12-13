"""Smoke test of P-0049 model.py on in-domain setups (lab-c, 2026-12-13)."""
import importlib.util, sys
spec = importlib.util.spec_from_file_location("m", sys.argv[1])
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
cases = {
    "A-C rest r0 4.5 T30": {"particles": [{"species": "A", "pos": [2.5, 5], "vel": [0, 0]}, {"species": "C", "pos": [7.0, 5], "vel": [0, 0]}], "duration": 30.0, "sample_dt": 0.02},
    "A-A fast r0 5 T30": {"particles": [{"species": "A", "pos": [2, 5], "vel": [1.5, 0.3]}, {"species": "A", "pos": [7, 5], "vel": [-1.5, 0]}], "duration": 30.0, "sample_dt": 0.02},
}
for k, s in cases.items():
    out = m.predict(s)
    print(k, "samples", len(out), "last", out[-1]["t"], out[-1]["particles"][0]["pos"])
