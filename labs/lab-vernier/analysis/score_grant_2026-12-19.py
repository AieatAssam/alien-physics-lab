"""Score lab-vernier 2026-12-19/r3/001 (grant run, 8 mixed counter-moving rows, T 20) against the frozen model.

Frozen model: labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py (unchanged).
Pre-registration (from the 2026-12-19 grant pitch): first miss (RMSE/L > 0.02) must come within 0.3 of the
data's first sub-1 approach, and not before it.
Read-only: writes nothing. Prints a summary to stdout.
"""
import importlib.util
import json
import math
import os

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
MODEL_PATH = os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py")
RES = os.path.join(REPO, "results/2026-12-19/r3/lab-vernier/001.json")
REQ = os.path.join(REPO, "requests/2026-12-19/r3/lab-vernier/001.json")
L = 10.0
BAR = 0.02
SMOOTH = 11  # samples (0.10 time units at dt 0.01) for the instantaneous miss

spec = importlib.util.spec_from_file_location("cm", MODEL_PATH)
cm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cm)

req = json.load(open(REQ))
res = json.load(open(RES))
setup = req["setup"]
species = [p["species"] for p in setup["particles"]]
pred = cm.predict(setup)
meas = res["samples"]
n = min(len(pred), len(meas))


def min_pair_sep(ps):
    return min(math.dist(ps[i]["pos"], ps[j]["pos"])
               for i in range(len(ps)) for j in range(i + 1, len(ps)))


# per-sample squared error (sum over particles and coordinates)
sq = []
sep_meas = []
sep_pred = []
for i in range(n):
    p = pred[i]["particles"]
    m = meas[i]["particles"]
    s = 0.0
    for k in range(len(p)):
        dx = p[k]["pos"][0] - m[k]["pos"][0]
        dy = p[k]["pos"][1] - m[k]["pos"][1]
        s += dx * dx + dy * dy
    sq.append(s)
    sep_meas.append(min_pair_sep(m))
    sep_pred.append(min_pair_sep(p))

nk = len(setup["particles"]) * 2
pooled = math.sqrt(sum(sq) / (n * nk)) / L
t_arr = [meas[i]["t"] for i in range(n)]

# first data sub-1 approach (measured, noisy: use smoothed window of 3 samples to avoid single-sample noise)
first_sub1_data = None
for i in range(1, n - 1):
    if min(sep_meas[i - 1], sep_meas[i], sep_meas[i + 1]) < 1.0:
        first_sub1_data = t_arr[i]
        break

# model sub-1 approach
first_sub1_model = None
for i in range(n):
    if sep_pred[i] < 1.0:
        first_sub1_model = t_arr[i]
        break

# instantaneous miss: windowed RMSE/L over SMOOTH samples
first_miss = None
for i in range(SMOOTH, n + 1):
    w = sq[i - SMOOTH:i]
    r = math.sqrt(sum(w) / (SMOOTH * nk)) / L
    if r > BAR:
        first_miss = t_arr[i - 1]
        break

# RMSE/L in clean windows (model min sep >= 2.0 throughout), and in the window before the data's sub-1 approach
def rmse_window(t_end):
    idx = [i for i in range(n) if t_arr[i] <= t_end]
    if not idx:
        return None
    return math.sqrt(sum(sq[i] for i in idx) / (len(idx) * nk)) / L

first_pre_sub2 = None
for i in range(n):
    if sep_pred[i] < 2.0:
        first_pre_sub2 = t_arr[i]
        break

print(f"request {req['request_id']}, species {''.join(species)}, n_samples {n}, T {t_arr[-1]}")
print(f"pooled RMSE/L whole run: {pooled:.4f}")
print(f"model first sub-2 approach: {first_pre_sub2}")
print(f"model first sub-1 approach: {first_sub1_model}")
print(f"data first sub-1 approach (3-sample filter): {first_sub1_data}")
print(f"first instantaneous miss (RMSE/L > {BAR} over {SMOOTH} samples): {first_miss}")
if first_miss is not None and first_sub1_data is not None:
    lag = first_miss - first_sub1_data
    print(f"miss minus data sub-1 approach: {lag:.2f} (pre-reg: 0 <= lag <= 0.3 means consistent with contact-onset)")
for tend in (1.0, 2.0, 3.0, 5.0):
    print(f"RMSE/L t<={tend}: {rmse_window(tend):.4f}")
