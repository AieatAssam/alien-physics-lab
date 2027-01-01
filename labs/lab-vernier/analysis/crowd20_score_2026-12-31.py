"""Pre-registered scorer for 2026-12-31/r3/lab-vernier/001-004 (8-body grant layout, sep 2.0 pairs, T 30).

Pre-registration (notebook, written before scoring):
  1. Repeat agreement: per-run RMSE/L from the run mean (001-003) <= 0.01 through t about 3.
  2. Onset: t_d = first sample where pooled RMS deviation of 001-003 from their mean exceeds 0.02 L (0.2 units).
     t_s = first time a pair's smoothed separation drops below 1.0 (5-sample moving average on the run mean,
     a crude stand-in for the fit the notebook asks for; disclosed). Prediction: t_s < 2 and t_d >= t_s.
  3. Perturbation: run 004 (x0 + 1e-6) should fall inside the spread of 001-003 for t_d.
Run with: python3 -I crowd20_score_2026-12-31.py
"""
import json
import math

BASE = "/home/runner/work/alien-physics-lab/alien-physics-lab/results/2026-12-31/r3/lab-vernier/"
L = 10.0


def load(n):
    d = json.load(open(BASE + f"{n:03d}.json"))
    ts = [s["t"] for s in d["samples"]]
    pos = [[p["pos"] for p in s["particles"]] for s in d["samples"]]
    return ts, pos


def rms_dev(runs, k):
    """pooled RMS deviation of each run from the mean, per sample, in units of L"""
    n = len(runs[0][k])
    out = []
    for s in range(n):
        num = 0.0
        cnt = 0
        for p in range(len(runs[0][k][s])):
            for c in range(2):
                mean = sum(r[k][s][p][c] for r in runs) / len(runs)
                num += sum((r[k][s][p][c] - mean) ** 2 for r in runs)
                cnt += len(runs)
        out.append(math.sqrt(num / cnt) / L)
    return out


def main():
    ts, _ = load(1)
    runs, runs_all = [], {}
    for n in (1, 2, 3, 4):
        t, p = load(n)
        runs_all[n] = (t, p)
    # sanity: same time grid
    for n in (2, 3, 4):
        assert runs_all[n][0] == ts
    r123 = [{"pos": runs_all[n][1]} for n in (1, 2, 3)]
    # rms dev within 001-003 by sample (use "pos" as the single key)
    dev = rms_dev([{"pos": runs_all[n][1]} for n in (1, 2, 3)], "pos")
    print("item 1: repeat agreement, pooled RMSE/L from mean (001-003)")
    for tt in (1, 2, 3, 4, 5, 10, 20, 30):
        idx = min(range(len(ts)), key=lambda i: abs(ts[i] - tt))
        print(f"  t={ts[idx]:5.2f} rmse/L={dev[idx]:.4f}")
    t_agree = max(ts[i] for i in range(len(ts)) if dev[i] <= 0.01 and all(
        dev[j] <= 0.01 for j in range(i + 1)) ) if False else None
    first_over = next((ts[i] for i in range(len(ts)) if dev[i] > 0.01), None)
    print(f"  first t with rmse/L > 0.01: {first_over}")

    # onset t_d: pooled deviation of 001-003 above 0.02 L (0.2 absolute); pooled over particles/coords
    t_d = next((ts[i] for i in range(len(ts)) if dev[i] > 0.02), None)
    print(f"item 2: t_d (pooled dev > 0.02 L) = {t_d}")

    # t_s: first time a pair's smoothed separation < 1.0 (run mean, 5-sample moving average)
    mean_pos = []
    for s in range(len(ts)):
        mean_pos.append([[sum(runs_all[n][1][s][p][c] for n in (1, 2, 3)) / 3 for c in range(2)] for p in range(8)])
    pairs = [(0, 1), (2, 3), (4, 5), (6, 7)]
    sep = {pr: [math.dist(mean_pos[s][pr[0]], mean_pos[s][pr[1]]) for s in range(len(ts))] for pr in pairs}
    t_s = None
    for pr in pairs:
        sm = [sum(sep[pr][max(0, i - 2): i + 3]) / len(sep[pr][max(0, i - 2): i + 3]) for i in range(len(ts))]
        first = next((ts[i] for i in range(len(ts)) if sm[i] < 1.0), None)
        print(f"  pair {pr}: first smoothed sep < 1.0 at t={first}")
        if first is not None and (t_s is None or first < t_s):
            t_s = first
    print(f"  t_s (earliest sub-1 pair approach) = {t_s}")

    # item 3: perturbation run 004 vs 001-003 envelope up to t_d
    dev4 = []
    t4, p4 = runs_all[4]
    for s in range(len(ts)):
        num = 0.0
        for p in range(8):
            for c in range(2):
                mean = sum(runs_all[n][1][s][p][c] for n in (1, 2, 3)) / 3
                num += (p4[s][p][c] - mean) ** 2
        dev4.append(math.sqrt(num / 16) / L)
    tcut = t_d if t_d is not None else ts[-1]
    idx = [i for i in range(len(ts)) if ts[i] <= tcut]
    print(f"item 3: run 004 rmse/L from 001-003 mean, max up to t_d: {max(dev4[i] for i in idx):.4f};"
          f" 001-003 pooled dev max up to t_d: {max(dev[i] for i in idx):.4f}")


if __name__ == "__main__":
    main()
