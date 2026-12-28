"""Score 2026-12-28/r1/lab-keystone/001 (pre-registered R1 probe) against P-0055 predict().

Usage: python3 -B -I score_R1_2026-12-28.py
Reads only the repo's committed request/result and papers/P-0055/model.py.
"""
import importlib.util
import json
import math

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
RID = "2026-12-28/r1/lab-keystone/001"

spec = importlib.util.spec_from_file_location("p55", REPO + "/papers/P-0055/model.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

req = json.load(open(f"{REPO}/requests/{RID}.json"))
res = json.load(open(f"{REPO}/results/{RID}.json"))
setup = req["setup"]
pred = m.predict(setup)
meas = res["samples"]

assert len(pred) == len(meas), (len(pred), len(meas))


def rmse_over(pairs):
    se, n = 0.0, 0
    for a, b in pairs:
        for pa, pb in zip(a["particles"], b["particles"]):
            se += (pa["pos"][0] - pb["pos"][0]) ** 2 + (pa["pos"][1] - pb["pos"][1]) ** 2
            n += 1
    return math.sqrt(se / n) / 10.0


full = rmse_over(zip(pred, meas))
t_le2 = rmse_over([(a, b) for a, b in zip(pred, meas) if a["t"] <= 2.0])
print("RMSE/L full", round(full, 4), " t<=2", round(t_le2, 4))

# Minimum pair separation, predicted and measured (sample times)
def minsep(samples):
    best = (1e9, None, None)
    for s in samples:
        p = s["particles"]
        for i in range(len(p)):
            for j in range(i + 1, len(p)):
                d = math.dist(p[i]["pos"], p[j]["pos"])
                if d < best[0]:
                    best = (d, s["t"], (p[i]["species"], p[j]["species"]))
    return best


def first_below(samples, thr):
    for s in samples:
        p = s["particles"]
        for i in range(len(p)):
            for j in range(i + 1, len(p)):
                if math.dist(p[i]["pos"], p[j]["pos"]) < thr:
                    return s["t"]
    return None


print("pred min sep", [round(x, 3) if isinstance(x, float) else x for x in minsep(pred)])
print("meas min sep", [round(x, 3) if isinstance(x, float) else x for x in minsep(meas)])
print("pred first below 2.5:", first_below(pred, 2.5))
print("meas first below 2.5:", first_below(meas, 2.5))

# Snapshot position error at 5-unit checkpoints
for T in [5.0, 10.0, 15.0, 20.0, 25.0, 30.0]:
    a = min(pred, key=lambda s: abs(s["t"] - T))
    b = min(meas, key=lambda s: abs(s["t"] - T))
    e = rmse_over([(a, b)])
    print(f"t={T:5.1f} snapshot RMSE/L {e:.4f}")

verdict = "clean-pass" if full <= 0.12 else ("contact-pass" if full <= 0.4 else "fail")
print("verdict vs bar 0.12 (clean):", verdict)
