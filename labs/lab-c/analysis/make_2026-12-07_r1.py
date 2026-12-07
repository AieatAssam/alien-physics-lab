"""Round 1, 2026-12-07 (lab-c): requests and PRE-REGISTERED predictions.

Writes out/requests/2026-12-07/r1/lab-c/NNN.json (schema-shaped) and
out/labs/lab-c/analysis/predictions_r1_2026-12-07.json, before any result exists.

Predictor for research runs: the clamped-K law (K = K5 = 17.834 for r < 5, the P-0043/P-0044
table above 5, P = 2.5, mass-aware, specular walls), i.e. the fit at alpha=1, s=0 from
fit_subfive_AB_2026-12-07.py. Its contact floor is r = 0.5 (window rule), so predicted
trajectories after measured contact are NOT claimed; only the pre-contact window is scored.

Review run 007 is predicted with P-0044's own predict() (in domain, C-C at separation 6).

Usage: python3 -I make_2026-12-07_r1.py <repo_root>
"""
import importlib.util
import json
import math
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
DATE, RND, LAB = "2026-12-07", "r1", "lab-c"
OUT_REQ = os.path.join(ROOT, "out/requests", DATE, RND, LAB)
OUT_PRED = os.path.join(ROOT, "out/labs/lab-c/analysis/predictions_r1_2026-12-07.json")


def load_mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


fit = load_mod("fit", os.path.join(ROOT, "out/labs/lab-c/analysis/fit_subfive_AB_2026-12-07.py"))
p0044 = load_mod("p0044", os.path.join(ROOT, "papers/P-0044/model.py"))

def P(species, pos, vel):
    return {"species": species, "pos": pos, "vel": vel}

REQS = [
    ("001", "research", None,
     "Contact probe, A-B at rest, sep 2.5 along x, dense sampling through collapse (dt 0.01). "
     "Pre-registered: clamped-K law matches measured positions to RMSE/L <= 0.010 before first measured sep < 0.5.",
     [P("A", [3.0, 5.0], [0.0, 0.0]), P("B", [5.5, 5.0], [0.0, 0.0])], 3.0, 0.01),
    ("002", "research", None,
     "A-B at rest, sep 4.5 along x, T 3. Tests the sub-5 start (r between 4.5 and 0.5) under the clamped-K law.",
     [P("A", [3.0, 5.0], [0.0, 0.0]), P("B", [7.5, 5.0], [0.0, 0.0])], 3.0, 0.05),
    ("003", "research", None,
     "A-B approaching from sep 4.5 at speed 0.3 each (moving sub-5 approach), T 4. Tests moving start under the clamped-K law.",
     [P("A", [2.0, 5.0], [0.3, 0.0]), P("B", [6.5, 5.0], [-0.3, 0.0])], 4.0, 0.05),
    ("004", "research", None,
     "A-A at rest, sep 3.0 (A-A has the largest charge product, q=1). Tests the clamped-K law for A-A below 5.",
     [P("A", [3.0, 5.0], [0.0, 0.0]), P("A", [6.0, 5.0], [0.0, 0.0])], 4.0, 0.02),
    ("005", "research", None,
     "B-B at rest, sep 3.0 (weakest attraction, q=0.5 each). Tests the clamped-K law for B-B below 5.",
     [P("B", [3.0, 5.0], [0.0, 0.0]), P("B", [6.0, 5.0], [0.0, 0.0])], 4.0, 0.02),
    ("006", "research", None,
     "Replicate of 001 at y = 3 (mirror of the layout, different chamber position), sep 2.5, dt 0.01, T 3. Noise and position check.",
     [P("A", [3.0, 3.0], [0.0, 0.0]), P("B", [5.5, 3.0], [0.0, 0.0])], 3.0, 0.01),
    ("007", "review", "P-0044",
     "Review of P-0044 (lab-a): C-C closing from sep 6 (approach 0.5 each), T 10. In domain: species C, 2 particles, sep 6. "
     "Species C is tested in closing (moving) motion, which P-0044 does not test.",
     [P("C", [2.0, 5.0], [0.5, 0.0]), P("C", [8.0, 5.0], [-0.5, 0.0])], 10.0, 0.05),
]


def predict_run(setup, species_model):
    if species_model == "clamp":
        K = fit.make_K(1.0, 0.0)
        parts = setup["particles"]
        sp = [p["species"] for p in parts]
        pos = [tuple(p["pos"]) for p in parts]
        vel = [tuple(p["vel"]) for p in parts]
        dt = setup["sample_dt"]
        t = 0.0
        out = []
        n = int(round(setup["duration"] / dt))
        for i in range(1, n + 1):
            target = round(i * dt, 9)
            while t < target - 1e-12:
                h = min(0.002, target - t)
                pos, vel = fit.step(pos, vel, sp, K, h)
                t += h
            out.append((target, [list(p) for p in pos]))
        return out
    raise ValueError(species_model)


def summarize(setup):
    traj = predict_run(setup, "clamp")
    best = (1e9, None)
    t_contact = None
    for t, pos in traj:
        s = math.dist(pos[0], pos[1])
        if s < best[0]:
            best = (s, t)
        if t_contact is None and s < 0.5:
            t_contact = t
    return {"pred_min_sep": round(best[0], 3), "pred_t_of_min": best[1],
            "pred_first_sep_below_0.5_at_t": t_contact}


def main():
    os.makedirs(OUT_REQ, exist_ok=True)
    preds = {}
    for nnn, acct, cites, purpose, parts, dur, dt in REQS:
        rid = f"{DATE}/{RND}/{LAB}/{nnn}"
        setup = {"particles": parts, "duration": dur, "sample_dt": dt}
        req = {
            "request_id": rid,
            "lab": LAB,
            "account": acct,
            "purpose": purpose,
            "setup": setup,
            "instruments": ["tracker"],
        }
        if cites:
            req["cites_paper"] = cites
        json.dump(req, open(os.path.join(OUT_REQ, nnn + ".json"), "w"), indent=2)
        cost = 1 + 0.02 * len(parts) * dur
        if nnn == "007":
            # P-0044's own predict() (in domain); record its prediction for the review run.
            pr = p0044.predict(setup)
            ms = [math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"]) for s in pr]
            preds[nnn] = {"model": "P-0044 predict()", "pred_min_sep": round(min(ms), 3),
                          "cost": round(cost, 3)}
        else:
            preds[nnn] = {"model": "clamped-K (fit alpha=1, s=0)", "cost": round(cost, 3),
                          **summarize(setup)}
        print(nnn, json.dumps(preds[nnn]))
    total_research = sum(p["cost"] for k, p in preds.items() if k != "007")
    print("research cost", round(total_research, 3), "review cost", preds["007"]["cost"])
    json.dump(preds, open(OUT_PRED, "w"), indent=2)


if __name__ == "__main__":
    main()
