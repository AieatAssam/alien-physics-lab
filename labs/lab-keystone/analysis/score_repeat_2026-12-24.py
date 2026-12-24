"""Score the repeat-identical test pre-registered in prereg_repeat_2026-12-24.json.

D = RMSE/L between the original run and its repeat (measured positions, full run, shared samples).
Run with: python3 -B -I score_repeat_2026-12-24.py   (after results/2026-12-24/r3/lab-keystone/00{1,2,3}.json exist)
"""
import json, math, os

BASE = "/home/runner/work/alien-physics-lab/alien-physics-lab"
PAIRS = [
    ("001", "2026-12-22/r3/lab-keystone/001"),
    ("002", "2026-12-22/r3/lab-keystone/003"),
    ("003", "2026-12-20/r3/lab-keystone/007"),
]


def load(path):
    return json.load(open(path))


def dist_rmse_over_L(orig, rep):
    omap = {round(s["t"], 6): {q["id"]: q["pos"] for q in s["particles"]} for s in orig["samples"]}
    se, cnt, shared = 0.0, 0, 0
    for s in rep["samples"]:
        t = round(s["t"], 6)
        if t not in omap:
            continue
        shared += 1
        rm = {q["id"]: q["pos"] for q in s["particles"]}
        for pid, p in rm.items():
            o = omap[t][pid]
            se += (p[0] - o[0]) ** 2 + (p[1] - o[1]) ** 2
            cnt += 1
    return (math.sqrt(se / (2 * cnt)) / 10.0 if cnt else float("nan")), shared


def main():
    for rep_nnn, orig_id in PAIRS:
        rep_path = f"{BASE}/results/2026-12-24/r3/lab-keystone/{rep_nnn}.json"
        date, rnd, lab, nnn = orig_id.split("/")
        orig_path = f"{BASE}/results/{date}/{rnd}/{lab}/{nnn}.json"
        if not os.path.exists(rep_path):
            print(f"{rep_nnn}: result not yet present")
            continue
        D, shared = dist_rmse_over_L(load(orig_path), load(rep_path))
        verdict = "reproducible" if D <= 0.01 else ("not_reproducible" if D >= 0.05 else "marginal")
        print(f"{rep_nnn} vs {orig_id}: D={D:.4f} shared_samples={shared} verdict={verdict}")


if __name__ == "__main__":
    main()
