"""Pre-registration for the 2027-01-02 grant run (lab-keystone): 8 mixed A/B/C, closest pair 0.9, moving, T 30.

Prediction = the P-0060 pair-sum law integrated on the exact proposed setup, with the domain guard bypassed
(the setup has a pair at 0.9, below the claim's 3.5 floor, so this is an extension test, not a claim check).
Writes prereg_2027-01-02_grant.json BEFORE the request is filed. Run with: python3 -B -I <this file>
"""
import importlib.util
import json
import math
from pathlib import Path

ROOT = Path("/home/runner/work/alien-physics-lab/alien-physics-lab")
MODEL = ROOT / "papers" / "P-0060" / "model.py"
PROPOSAL = ROOT / "grants" / "2027-01-02" / "proposals" / "lab-keystone.json"
OUT = ROOT / "out" / "labs" / "lab-keystone" / "analysis" / "prereg_2027-01-02_grant.json"

spec = importlib.util.spec_from_file_location("p0060", MODEL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

setup = json.loads(PROPOSAL.read_text(encoding="utf-8"))["setup"]
parts = setup["particles"]
sp = [p["species"] for p in parts]
pos = [[float(p["pos"][0]), float(p["pos"][1])] for p in parts]
vel = [[float(p["vel"][0]), float(p["vel"][1])] for p in parts]
dur, dt = float(setup["duration"]), float(setup["sample_dt"])

# Initial pairwise distances (for domain bookkeeping and the closest-pair check)
pair_d = {}
for i in range(len(pos)):
    for j in range(i + 1, len(pos)):
        pair_d[f"{i}-{j}"] = round(math.dist(pos[i], pos[j]), 4)
closest = min(pair_d.items(), key=lambda kv: kv[1])

n_samp = int(round(dur / dt))
samples = []
min_pair = []  # (t, min pair distance, pair)
t = 0.0
for k in range(n_samp + 1):
    target = round(k * dt, 9)
    while t < target - 1e-12:
        h = min(mod.H, target - t)
        pos, vel = mod._step(pos, vel, sp, h)
        t += h
    t = target
    dmin, dpair = min(
        ((math.dist(pos[i], pos[j]), (i, j)) for i in range(len(pos)) for j in range(i + 1, len(pos))),
        key=lambda x: x[0],
    )
    min_pair.append((t, dmin, dpair))
    samples.append({"t": target, "particles": [
        {"id": q, "species": sp[q], "pos": [round(pos[q][0], 6), round(pos[q][1], 6)]} for q in range(len(pos))]})

# Onset: first time any pair is below 1.0 (sub-1 regime) and first time below 0.5
def first_below(thr):
    for t_, d_, _ in min_pair:
        if d_ < thr:
            return t_
    return None

summary = {
    "request_setup": "grant 2027-01-02: 8 mixed A/B/C, closest pair 0.9 (A0-C1), others >= 1.8 at start, T 30, sample_dt 0.1",
    "model": "papers/P-0060/model.py (P-0057/P-0059/P-0060 pair-sum law), RK4 h=0.002, specular walls, force floor 0.5",
    "initial_pair_distances": pair_d,
    "closest_initial_pair": {"pair": closest[0], "distance": closest[1]},
    "predicted_first_time_pair_below_1": first_below(1.0),
    "predicted_first_time_pair_below_0.5": first_below(0.5),
    "predicted_min_pair_over_run": round(min(d for _, d, _ in min_pair), 4),
    "predicted_t_at_min_pair": min(min_pair, key=lambda x: x[1])[0],
    "predicted_samples_for_scoring": samples,
    "scoring_rule": (
        "RMSE/L (tools/editor.py:traj_error, side 10) of tracker positions vs these predicted samples over the full run. "
        "Pre-registered bar: full-run RMSE/L <= 0.6 (P-0059 bound). Onset timing scored against first_below thresholds."
    ),
    "pre_registered_before_filing": True,
}

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(summary, indent=1), encoding="utf-8")
print("closest initial pair:", closest)
print("predicted first < 1.0:", summary["predicted_first_time_pair_below_1"])
print("predicted first < 0.5:", summary["predicted_first_time_pair_below_0.5"])
print("predicted min pair over run:", summary["predicted_min_pair_over_run"], "at t", summary["predicted_t_at_min_pair"])
print("samples:", len(samples), "written:", OUT)
