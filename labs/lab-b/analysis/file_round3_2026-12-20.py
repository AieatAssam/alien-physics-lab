# Writes lab-b round-3 requests for 2026-12-20 (run with python3 -I).
# Grant: 001 = proposal setup (pre-registered T12), 002 = same ICs to T30, 003 = replicate of 001.
# Research: 004 = C-C circular at sep 5.0 (radius test of C-C breathing), 005 = B-B circular at sep 3.2 with
# velocities reversed (velocity-odd term test). Circular speeds from labs/lab-b/analysis/lawlib.py.
import json, math, os, sys

ROOT = sys.argv[1]
OUT = os.path.join(ROOT, "out", "requests", "2026-12-20", "r3", "lab-b")
os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(ROOT, "labs", "lab-b", "analysis"))
import lawlib as lw

prop = json.load(open(os.path.join(ROOT, "grants", "2026-12-20", "proposals", "lab-b.json")))
grant_setup = prop["setup"]  # 8 particles, T12, dt 0.02

def pair_setup(species, sep, duration, sample_dt, reverse=False):
    pos = [[5.0 - sep / 2, 5.0], [5.0 + sep / 2, 5.0]]
    a = lw.accel(pos, [species, species], "flat")
    v = math.sqrt(math.hypot(*a[0]) * (sep / 2))
    vel = [[0.0, -v], [0.0, v]]
    if reverse:
        vel = [[0.0, v], [0.0, -v]]
    parts = [{"species": species, "pos": pos[i], "vel": vel[i]} for i in range(2)]
    return {"particles": parts, "duration": duration, "sample_dt": sample_dt}

reqs = {}
reqs["001"] = ("grant", grant_setup, (
    "Pre-registered grant run (proposal lab-b 2026-12-20). 8 mixed A/B/C particles, 2x4 grid at 1.3 spacing, "
    "all moving, T12. Flat pair sum predicts. Bars from the proposal: RMSE/L <= 0.02 while min sep > 2.5; "
    "> 0.05 once contact forms. Added before results: C-C at sep 3.2 breathes off the flat prediction "
    "(2026-12-19/r3/002), so an error above 0.02 with min sep above 2.5 is attributed to the C-pair law, not contact."))
reqs["002"] = ("grant", grant_setup | {"duration": 30.0}, (
    "Same initial condition as 2026-12-20/r3/lab-b/001, extended to T30 (exam horizon). Scored on t <= 12 with the "
    "001 bars, and on the full run. Pre-registered: RMSE/L at T30 >= 0.05 marks a horizon limit of the flat pair "
    "sum for mixed crowds, even if t <= 12 holds."))
reqs["003"] = ("grant", grant_setup, (
    "Replicate of 2026-12-20/r3/lab-b/001 (identical inputs, T12). Measures run-to-run spread of the crowd error. "
    "If the two T12 RMSE/L values differ by more than 0.005, the 0.02 bar carries that spread and the claim must say so."))
reqs["004"] = ("research", pair_setup("C", 5.0, 30.0, 0.02), (
    "Wall-free circular C-C orbit at separation 5.0 (centred 5,5), speed from the flat law. Tests whether the C-C "
    "breathing at sep 3.2 (2026-12-19/r3/002: sep 1.8 to 3.3, flat predicts 3.20) is radius-dependent. Pre-registered "
    "T30 final RMSE/L: <= 0.010 holds at r 5 (failure is near r 3); >= 0.050 means a radius-independent C-C failure."))
orig = json.load(open(os.path.join(ROOT, "requests", "2026-12-19", "r2", "lab-b", "001.json")))
rev_setup = {"duration": orig["setup"]["duration"], "sample_dt": orig["setup"]["sample_dt"], "particles": [
    {"species": p["species"], "pos": p["pos"], "vel": [-p["vel"][0], -p["vel"][1]]} for p in orig["setup"]["particles"]]}
reqs["005"] = ("research", rev_setup, (
    "Velocity-reversed copy of 2026-12-19/r2/lab-b/001 (B-B circular, sep 3.2, same positions). The flat law is "
    "time-reversible, so it predicts the mirror orbit. Pre-registered: the measured angle still runs ahead of the "
    "prediction in its own rotation sense and T30 RMSE/L is 0.054 to 0.10 (forward 0.077): no velocity-odd term. "
    "T30 below 0.02, or the angle lagging the prediction, indicates a velocity-odd term."))

for nnn, (acct, setup, purpose) in reqs.items():
    assert len(purpose) <= 500, (nnn, len(purpose))
    rid = "2026-12-20/r3/lab-b/" + nnn
    doc = {"request_id": rid, "lab": "lab-b", "account": acct, "purpose": purpose,
           "setup": setup, "instruments": ["tracker"]}
    cost = 1 + 0.02 * len(setup["particles"]) * setup["duration"]
    path = os.path.join(OUT, nnn + ".json")
    json.dump(doc, open(path, "w"), indent=2)
    print(rid, acct, "cost %.2f" % cost, "samples %d" % round(setup["duration"] / setup["sample_dt"]),
          "C-speed/rev:", [round(abs(p["vel"][1]), 6) for p in setup["particles"]][:2])
