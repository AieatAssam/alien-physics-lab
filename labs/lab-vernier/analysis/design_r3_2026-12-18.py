"""Round 3, 2026-12-18 design (lab-vernier). Writes requests and a pre-registration record. Imports only the frozen model.

Requests:
  001  grant    8 mixed particles, 2.2-spaced grid at rest, T 20, sample_dt 0.01 (identical to the winning proposal)
  002  research A-B at rest, sep 3.5, T 1.5 (pre-contact control for 2026-12-16/r3/003, which was carved out)
  003  research A-A at rest, sep 3.5, T 1.5 (same-species edge bracket: sep 3.0 fails, sep 4.0 passes)
  004  research A-A at rest, sep 3.25, T 1.5 (same-species edge bracket)
  005  research A-B-C triangle, side 3.5, at rest, T 1.5 (pre-contact many-body test; no pair inside 1.0 in the window)

Pre-registration (frozen before any result):
  - Pair infall (first pair inside 1.0) is taken from the DATA, not the model. A run is scored only if no pair is inside
    1.0 in its window. Windows here end at T 1.5, before the predicted infall (model first sub-1 time is recorded per run).
  - Pass bar for 002-005: pooled RMSE/L <= 0.02 over the whole window.
  - Grant 001: a model miss (> 0.02) before the first data sub-1 approach refutes the contact-onset reading.
    A miss within 0.3 time units after the first sub-1 approach is consistent with it.
"""
import importlib.util
import json
import math
import os

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
OUT = os.path.join(REPO, "out")
DAY, ROUND, LAB = "2026-12-18", "r3", "lab-vernier"
MODEL_PATH = os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py")
L = 10.0
BAR = 0.02

spec = importlib.util.spec_from_file_location("cm", MODEL_PATH)
cm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cm)


def part(sp, x, y, vx=0.0, vy=0.0):
    return {"species": sp, "pos": [x, y], "vel": [vx, vy]}


def request(n, account, purpose, parts, duration, sample_dt):
    return {
        "request_id": f"{DAY}/{ROUND}/{LAB}/{n:03d}",
        "lab": LAB,
        "account": account,
        "purpose": purpose,
        "setup": {"particles": parts, "duration": duration, "sample_dt": sample_dt},
        "instruments": ["tracker"],
    }


def cost(req):
    k = 0.02  # season k, confirmed on every result (notebook)
    s = req["setup"]
    return 1 + k * len(s["particles"]) * s["duration"]


def pair_min_sep(parts_model_out):
    """min pair separation and first sub-1 time from model trajectory."""
    first = None
    for s in parts_model_out:
        ps = s["particles"]
        k = len(ps)
        if k > 1 and min(math.dist(ps[i]["pos"], ps[j]["pos"]) for i in range(k) for j in range(i + 1, k)) < 1.0:
            first = s["t"]
            break
    return first


REQS = [
    request(
        1, "grant",
        "8 mixed particles (A,B,C,A / B,C,A,B) on a 2.2-spaced grid at rest, T 20. Identical to the winning proposal "
        "grants/2026-12-18/proposals/lab-vernier.json. Tests whether model misses begin at the first sub-1 pair approach "
        "(pre-reg: a miss > 0.02 before that approach refutes the contact-onset reading).",
        [part("A", 2.0, 4.0), part("B", 4.2, 4.0), part("C", 6.4, 4.0), part("A", 8.6, 4.0),
         part("B", 2.0, 6.2), part("C", 4.2, 6.2), part("A", 6.4, 6.2), part("B", 8.6, 6.2)],
        20.0, 0.01),
    request(
        2, "research",
        "A-B at rest, sep 3.5, T 1.5: pre-contact mixed-pair control. Same geometry as 2026-12-16/r3/003 with the window cut "
        "before the pair infall (~2.3), so no carve-out is needed.",
        [part("A", 3.25, 5.0), part("B", 6.75, 5.0)], 1.5, 0.0015),
    request(
        3, "research",
        "A-A at rest, sep 3.5, T 1.0: same-species edge bracket (sep 3.0 fails, sep 4.0 passes). T cut to 1.0 because the frozen "
        "model puts the A-A infall at ~1.49 (2.5 margin lost otherwise). Low power: pre-contact check only.",
        [part("A", 3.25, 5.0), part("A", 6.75, 5.0)], 1.0, 0.001),
    request(
        4, "research",
        "A-A at rest, sep 3.25, T 1.0: same-species edge bracket between 3.0 (fail) and 3.5. T 1.0 because the model infall is ~1.29.",
        [part("A", 3.375, 5.0), part("A", 6.625, 5.0)], 1.0, 0.001),
    request(
        5, "research",
        "A-B-C triangle, side 3.5, at rest, T 1.5: pre-contact many-body test. Tests whether a many-body term appears before "
        "any pair is inside 1.0 (2026-12-15/r3/002 at the same side misses only after its first sub-1 approach at 2.17).",
        [part("A", 3.0, 3.0), part("B", 6.5, 3.0), part("C", 4.75, 3.0 + 3.5 * math.sqrt(3) / 2)],
        1.5, 0.0015),
]


def main():
    prereg = {"day": DAY, "round": ROUND, "lab": LAB, "model": "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py",
              "bar_rmse_over_L": BAR, "runs": {}}
    total = 0.0
    for r in REQS:
        n = int(r["request_id"][-3:])
        c = cost(r)
        total += c
        sp = "".join(p["species"] for p in r["setup"]["particles"])
        # model-predicted first sub-1 approach (sparse record; the model is frozen and used only for the pre-reg)
        pred = cm.predict(r["setup"])
        prereg["runs"][f"{n:03d}"] = {
            "account": r["account"], "species": sp, "n": len(r["setup"]["particles"]),
            "duration": r["setup"]["duration"], "sample_dt": r["setup"]["sample_dt"], "cost": round(c, 4),
            "model_first_sub1": pair_min_sep(pred),
            "model_min_pair_sep_in_window": round(min(
                min(math.dist(s["particles"][i]["pos"], s["particles"][j]["pos"])
                    for i in range(len(s["particles"])) for j in range(i + 1, len(s["particles"])))
                for s in pred if len(s["particles"]) > 1), 4),
        }
        d = os.path.join(OUT, "requests", DAY, ROUND, LAB)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, f"{n:03d}.json"), "w") as fh:
            json.dump(r, fh, indent=2)
            fh.write("\n")
    prereg["total_cost_estimate"] = round(total, 4)
    with open(os.path.join(OUT, "labs", LAB, "analysis", f"prereg_{ROUND}_{DAY}.json"), "w") as fh:
        json.dump(prereg, fh, indent=2)
        fh.write("\n")
    print(json.dumps(prereg, indent=2))


if __name__ == "__main__":
    main()
