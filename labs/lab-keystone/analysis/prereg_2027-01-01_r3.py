"""Pre-registration for round 3 (2027-01-01), lab-keystone.

Target: P-0059 law (same K table as P-0057/P-0060) in the sub-3.5 band for a repulsive A-C pair at rest.
The law is K flat at 16.941 for r <= 2.5, so K(r) = 16.941 / r^2.5 there. This is an extrapolation
never tested by our data. Predictions are written to prereg_2027-01-01_r3.json BEFORE the requests are filed.

Ungated copy of the P-0059 integrator (P-0059's predict() refuses r < 1.0, and the 0.7 case needs the floor region).
"""
import importlib.util, json, math
from pathlib import Path
REPO = Path("/home/runner/work/alien-physics-lab/alien-physics-lab")
spec = importlib.util.spec_from_file_location("p0059", REPO / "papers/P-0059/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

T, DT = 2.0, 0.02
CX, CY = 5.0, 5.0
CASES = {"r07": 0.7, "r10": 1.0, "r15": 1.5, "r20": 2.0}

def ungated_predict(setup):
    parts = setup["particles"]
    sp = [p["species"] for p in parts]
    pos = [list(map(float, p["pos"])) for p in parts]
    vel = [list(map(float, p["vel"])) for p in parts]
    n_samp = int(round(setup["duration"] / setup["sample_dt"]))
    out, t = [], 0.0
    for i in range(n_samp + 1):
        target = round(i * setup["sample_dt"], 9)
        while t < target - 1e-12:
            h = min(m.H, target - t)
            pos, vel = m._step(pos, vel, sp, h)
            t += h
        t = target
        out.append({"t": target, "particles": [{"id": k, "species": sp[k], "pos": list(pos[k])} for k in range(len(pos))]})
    return out

prereg = {"date": "2027-01-01", "round": "r3", "lab": "lab-keystone", "model": "P-0059 law, ungated integrator",
          "written_before_filing": True, "T": T, "sample_dt": DT,
          "pass_rule": "RMSE/L over t<=2 <= 0.05 for each run means the flat K below 2.5 holds for A-C repulsion at that r. Above 0.1 is a clear failure of the K table in that band.",
          "entries": {}}
for key, r in CASES.items():
    setup = {"particles": [
        {"species": "A", "pos": [CX - r / 2, CY], "vel": [0.0, 0.0]},
        {"species": "C", "pos": [CX + r / 2, CY], "vel": [0.0, 0.0]}],
        "duration": T, "sample_dt": DT}
    pred = ungated_predict(setup)
    (REPO / "out/labs/lab-keystone/analysis" / f"pred_r3_{key}.json").write_text(json.dumps(pred))
    mins = min(math.dist(p["particles"][0]["pos"], p["particles"][1]["pos"]) for p in pred)
    prereg["entries"][key] = {"r": r, "setup": setup, "pred_min_sep": round(mins, 4),
                              "pred_final": [p["pos"] for p in pred[-1]["particles"]]}
    print(key, r, "pred min sep", round(mins, 3), "pred final", [[round(c, 3) for c in p["pos"]] for p in pred[-1]["particles"]])
(REPO / "out/labs/lab-keystone/analysis/prereg_2027-01-01_r3.json").write_text(json.dumps(prereg, indent=1))
