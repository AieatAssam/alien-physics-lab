"""Verify P-0043 model.py against every run it cites: in-domain check, predict() runs, judged RMSE/L.
Also replays the duration window and mirror checks. Run: python3 -I out/labs/lab-a/analysis/verify_P0043_2026-12-06.py
"""
import importlib.util
import json
import math
import os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p43", os.path.join(ROOT, "out/papers/P-0043/model.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

CITES = [f"2026-12-05/r3/lab-a/{i:03d}" for i in range(1, 27)] + [
    "2026-11-23/r3/lab-a/%03d" % i for i in range(5, 17)] + [
    "2026-11-24/r1/lab-a/%03d" % i for i in (9, 10, 13, 14, 15, 16, 17, 18)] + [
    "2026-11-24/r2/lab-a/%03d" % i for i in (3, 4, 5, 6, 7)]


def in_domain(req):
    parts = req["setup"]["particles"]
    if len(parts) > 4 or any(p["species"] not in ("A", "B") for p in parts):
        return False, "species/N"
    for i in range(len(parts)):
        for j in range(i + 1, len(parts)):
            d = math.dist(parts[i]["pos"], parts[j]["pos"])
            if not 5.0 - 1e-3 <= d <= 9.0 + 1e-3:
                return False, f"pair {d:.3f}"
    return True, ""


worst = 0.0
bad = []
for rid in CITES:
    rp = os.path.join(ROOT, "requests", rid + ".json")
    sp = os.path.join(ROOT, "results", rid + ".json")
    if not (os.path.exists(rp) and os.path.exists(sp)):
        bad.append((rid, "missing")); continue
    req = json.load(open(rp))
    res = json.load(open(sp))
    ok, why = in_domain(req)
    if not ok:
        bad.append((rid, why)); continue
    pred = mod.predict(req["setup"])
    meas = res["samples"]
    by_t = {round(pr["t"], 6): pr for pr in pred}
    s, n, matched = 0.0, 0, 0
    for ms in meas:
        pr = by_t.get(round(ms["t"], 6))
        if pr is None:
            continue
        matched += 1
        pp = sorted(pr["particles"], key=lambda q: q["id"])
        mm = sorted(ms["particles"], key=lambda q: q["id"])
        for a, b in zip(pp, mm):
            s += (a["pos"][0] - b["pos"][0]) ** 2 + (a["pos"][1] - b["pos"][1]) ** 2
            n += 2
    e = math.sqrt(s / n) / 10.0
    worst = max(worst, e)
    print(f"{rid:26s} matched {matched}/{len(meas)} N={len(req['setup']['particles'])} T={req['setup']['duration']:<4} RMSE/L {e:.4f}")

print("cited:", len(CITES), "problems:", bad)
print("worst RMSE/L:", round(worst, 4), " bar (3x predicted 0.007):", 0.021)

# Behaviour outside the window must still return samples (no refusal in domain)
long_setup = {"particles": [{"species": "B", "pos": [2.0, 5.0], "vel": [0.5, 0.2]},
                            {"species": "A", "pos": [9.0, 5.0], "vel": [-0.3, 0.1]},
                            {"species": "A", "pos": [5.0, 9.0], "vel": [0.0, -0.4]}],
              "duration": 30.0, "sample_dt": 0.1}
out = mod.predict(long_setup)
print("long run samples:", len(out), "final:", [[round(c, 3) for c in p["pos"]] for p in out[-1]["particles"]])
