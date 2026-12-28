"""Freeze H1 (base pair law, c_att=c_rep=1) predictions for 2026-12-28 r2 lab-a 001-007,
then score them at T<=0.5 and T<=1. Freeze happens before scoring: predictions are written first.
usage: freeze_score_r2_2026-12-28.py FREEZE|SCORE"""
import json, math, os, sys
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis")
import sim2

BASE = "/home/runner/work/alien-physics-lab/alien-physics-lab"
DAY = "2026-12-28"
PRED = f"{BASE}/out/labs/lab-a/analysis/preds_{DAY}"
IDS = [f"{i:03d}" for i in range(1, 8)]
P = {"mode": "H1", "c_att": 1.0, "c_rep": 1.0}

def freeze():
    os.makedirs(PRED, exist_ok=True)
    for rid in IDS:
        req = json.load(open(f"{BASE}/requests/{DAY}/r2/lab-a/{rid}.json"))
        res = json.load(open(f"{BASE}/results/{DAY}/r2/lab-a/{rid}.json"))
        setup = dict(req["setup"]); setup["_samples"] = res["samples"]
        grid = sim2.predict(setup, P)
        out = {str(round(t, 6)): [list(map(float, p)) for p in pos] for t, pos in grid.items()}
        json.dump({"request": rid, "law": "H1 c_att=1 c_rep=1 (base K law, no short-range scale)",
                   "frozen_before_scoring": True, "predictions": {"H1_11": out}},
                  open(f"{PRED}/{rid}.json", "w"))
        print("froze", rid)

def score():
    for rid in IDS:
        req = json.load(open(f"{BASE}/requests/{DAY}/r2/lab-a/{rid}.json"))
        res = json.load(open(f"{BASE}/results/{DAY}/r2/lab-a/{rid}.json"))
        pred = json.load(open(f"{PRED}/{rid}.json"))["predictions"]["H1_11"]
        pair = "".join(q["species"] for q in req["setup"]["particles"])
        sep = math.dist(req["setup"]["particles"][0]["pos"], req["setup"]["particles"][1]["pos"])
        vals = []
        for tmax in (0.5, 1.0):
            se = n = 0
            for s in res["samples"]:
                t = round(s["t"], 6)
                if t > tmax + 1e-9 or str(t) not in pred:
                    continue
                for q, p in zip(s["particles"], pred[str(t)]):
                    for k in range(2):
                        se += (p[k] - q["pos"][k]) ** 2; n += 1
            vals.append(math.sqrt(se / n) / 10)
        print(rid, pair, f"sep0={sep:.2f}", f"T<=0.5 {vals[0]:.4f}", f"T<=1 {vals[1]:.4f}", "events", len(res["events"]))

if __name__ == "__main__":
    {"FREEZE": freeze, "SCORE": score}[sys.argv[1]]()
