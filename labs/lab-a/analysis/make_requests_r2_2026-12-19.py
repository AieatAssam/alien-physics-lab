"""Writes lab-a round-2 2026-12-19 research requests (tail-shape discrimination, 2 particles, T 30).
Pre-registration is in out/labs/lab-a/NOTEBOOK.md (written before filing). Cost 2.2 each, 13.2 total on research."""
import json, os
OUT = "/home/runner/work/alien-physics-lab/alien-physics-lab/out/requests/2026-12-19/r2/lab-a"
os.makedirs(OUT, exist_ok=True)
PRE = "Tail-shape test (Plumbline, r2 2026-12-19, pre-registered in NOTEBOOK). "
RUNS = [
 ("001", "A", [0.6,1.5], [0,0], "C", [9.6,7.0], [-0.3,0.0],
  PRIMARY := "Primary. A-C, C launched inward (-0.3,0), sep 9.8 to 12.8, run 1 of 2. Discriminates flat / flat x0.7 / (9/r)^1.5 (predicted RMSE/L vs flat 0.051 / 0.032)."),
 ("002", "A", [0.6,1.5], [0,0], "C", [9.6,7.0], [-0.3,0.0],
  "Primary. A-C, C launched inward (-0.3,0), repeat 2 of 2."),
 ("003", "B", [0.6,1.5], [0,0], "C", [9.6,7.0], [-0.3,0.0],
  "Primary. B-C, C launched inward (-0.3,0), species check, run 1 of 2 (flat vs x0.7 0.049; vs (9/r)^1.5 0.021)."),
 ("004", "B", [0.6,1.5], [0,0], "C", [9.6,7.0], [-0.3,0.0],
  "Primary. B-C, C launched inward (-0.3,0), repeat 2 of 2."),
 ("005", "A", [0.5,0.5], [0,0], "C", [9.5,9.5], [0.0,0.0],
  "Secondary. A-C at rest, sep 12.7 to 13.7 (far tail, flat vs x0.7 0.014, vs (9/r)^1.5 0.017), run 1 of 2."),
 ("006", "A", [0.5,0.5], [0,0], "C", [9.5,9.5], [0.0,0.0],
  "Secondary. A-C at rest, sep 12.7 to 13.7, repeat 2 of 2."),
]
for n, s1, p1, v1, s2, p2, v2, purpose in RUNS:
    req = {
      "request_id": f"2026-12-19/r2/lab-a/{n}",
      "lab": "lab-a",
      "account": "research",
      "purpose": PRE + purpose,
      "setup": {"particles": [
          {"species": s1, "pos": p1, "vel": v1},
          {"species": s2, "pos": p2, "vel": v2}],
        "duration": 30.0, "sample_dt": 0.05},
      "instruments": ["tracker", "census"],
    }
    assert len(req["purpose"]) <= 500
    with open(os.path.join(OUT, f"{n}.json"), "w") as f:
        json.dump(req, f, indent=2); f.write("\n")
    print("wrote", n, s1, s2)
