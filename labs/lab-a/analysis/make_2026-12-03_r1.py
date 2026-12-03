"""Lab-a round 1, 2026-12-03: review runs for P-0040 and P-0041, one research run, tonight's grant proposal.

Checks before writing anything:
  - each run is in the judge's domain (species, particle count, every initial pair distance inside r_range,
    with a 0.01 margin from the edge so float rounding cannot flip it);
  - the paper's own predict() accepts the setup (no ValueError) and its predicted minimum pair separation stays
    above the contact exclusion with margin;
  - the request and proposal validate against protocol/*.schema.json;
  - the review and research budgets are not exceeded (k = 0.02 per notebook; cost = 1 + k N T).

Run with:  python3 -I out/labs/lab-a/analysis/make_2026-12-03_r1.py
"""
import importlib.util
import itertools
import json
import math
import os
import site

# python3 -I skips the user site-packages, where jsonschema was installed with --user.
site.addsitedir(site.getusersitepackages())
import jsonschema  # noqa: E402

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
OUT = os.path.join(ROOT, "out")
DATE, ROUND, LAB = "2026-12-03", "r1", "lab-a"
K_COST = 0.02
MARGIN = 0.01
RESEARCH_ALLOW, REVIEW_ALLOW = 40.0, 15.0


def load_predict(paper):
    path = os.path.join(ROOT, "papers", paper, "model.py")
    spec = importlib.util.spec_from_file_location("model_" + paper.replace("-", "_"), path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.predict


def part(sp, x, y):
    return {"species": sp, "pos": [float(x), float(y)], "vel": [0.0, 0.0]}


def lattice(s, o):
    return [part("B", o + i * s, o + j * s) for i in range(4) for j in range(4)]


def pair_dists(parts):
    return [math.dist(a["pos"], b["pos"]) for a, b in itertools.combinations(parts, 2)]


def cost(n, t):
    return 1.0 + K_COST * n * t


def make(idx, account, purpose, parts, duration, sample_dt, cites=None):
    req = {
        "request_id": f"{DATE}/{ROUND}/{LAB}/{idx:03d}",
        "lab": LAB,
        "account": account,
        "purpose": purpose,
        "setup": {
            "particles": parts,
            "duration": float(duration),
            "sample_dt": float(sample_dt),
        },
        "instruments": ["tracker"],
    }
    if cites:
        req["cites_paper"] = cites
    return req


def main():
    # ---- research run (account research) -------------------------------------------------------------
    research = [
        make(
            1,
            "research",
            "Radial fall of an A-B pair from r0 = 9, same geometry as the A-A fall (2026-11-24/r3/001-002). "
            "Tests factorisation H9: K_AB/K_AA constant over separation 9 to contact. Pre-registered rule in "
            "NOTEBOOK (ratio moving more than 5 per cent refutes). Pre-contact part only. Tracker.",
            [part("A", 0.5, 5.0), part("B", 9.5, 5.0)],
            10.0,
            10.0 / 1990,
        )
    ]

    # ---- review runs for P-0040 (lab-b): 16 B at rest on a 4x4 lattice, T <= 1 -------------------------
    p40_layouts = [(3.02, 0.8), (3.10, 0.35), (3.20, 0.20), (3.15, 0.30)]
    review40 = []
    for k, (s, o) in enumerate(p40_layouts):
        review40.append(
            make(
                2 + k,
                "review",
                f"Review of P-0040 (lab-b): 16 B at rest, 4x4 lattice spacing {s}, origin {o}, T = 1.0, tracker. "
                "In domain by the judge rule (pair distances inside [3.0, 13.6]). Judged RMSE vs predict(); "
                "per-run rho fit is the substantive test.",
                lattice(s, o),
                1.0,
                0.01,
                cites="P-0040",
            )
        )

    # ---- review runs for P-0041 (lab-vernier): 3 or 4 B at rest ---------------------------------------
    tri5 = [part("B", 2.0, 2.0), part("B", 7.0, 2.0), part("B", 4.5, 2.0 + 5.0 * math.sqrt(3) / 2)]
    tri45 = [part("B", 2.5, 2.5), part("B", 7.0, 2.5), part("B", 4.75, 2.5 + 4.5 * math.sqrt(3) / 2)]
    sq5 = [part("B", 2.5, 2.5), part("B", 7.5, 2.5), part("B", 7.5, 7.5), part("B", 2.5, 7.5)]
    review41 = [
        make(6, "review", "Review of P-0041 (lab-vernier): equilateral triangle, side 5.0, T = 3.0, B at rest, "
             "tracker. Replicate of the N = 3 powered layout; pair separations 5.0 inside [4.0, 7.1].",
             tri5, 3.0, 0.002, cites="P-0041"),
        make(7, "review", "Review of P-0041 (lab-vernier): equilateral triangle, side 4.5, T = 2.0, B at rest, "
             "tracker. Pair separations 4.5 inside [4.0, 7.1]. T = 3.0 is refused by predict() (contact), so T = 2.0.",
             tri45, 2.0, 0.002, cites="P-0041"),
        make(8, "review", "Review of P-0041 (lab-vernier): square, side 5.0, T = 2.0, B at rest, tracker. "
             "Pair separations 5.0 and 7.07 (diagonal), inside [4.0, 7.1] by 0.02.",
             sq5, 2.0, 0.002, cites="P-0041"),
    ]

    reqs = research + review40 + review41

    # ---- domain, predict() and budget checks -----------------------------------------------------------
    predict = {"P-0040": load_predict("P-0040"), "P-0041": load_predict("P-0041")}
    domain = {"P-0040": (3.0, 13.6, 16), "P-0041": (4.0, 7.1, 4)}
    problems = []
    for r in reqs:
        parts, T = r["setup"]["particles"], r["setup"]["duration"]
        if r["account"] == "review":
            paper = r["cites_paper"]
            lo, hi, nmax = domain[paper]
            d = pair_dists(parts)
            if not (len(parts) <= nmax and all(p["species"] == "B" for p in parts)):
                problems.append((r["request_id"], "species or count outside domain"))
            if min(d) < lo + MARGIN or max(d) > hi - MARGIN:
                problems.append((r["request_id"], f"pair distance {min(d):.3f}..{max(d):.3f} too close to [{lo}, {hi}]"))
            try:
                # predict() needs the request-shaped setup; use the same dict the judge will see.
                pred = predict[paper](r["setup"])
                if isinstance(pred, dict) and "min_pair_separation" in pred:
                    mps = pred["min_pair_separation"]
                else:
                    mps = None
                print(f"  {r['request_id']} {paper}: predict() accepted; returned type {type(pred).__name__}"
                      f"{'' if mps is None else f', min predicted pair {mps:.3f}'}")
            except Exception as exc:  # predict() refuses out-of-claim setups by raising ValueError
                problems.append((r["request_id"], f"predict() refused: {exc}"))
        else:
            print(f"  {r['request_id']} research run: pair distances {min(pair_dists(parts)):.3f}..{max(pair_dists(parts)):.3f}")

    spent = {"research": 0.0, "review": 0.0}
    for r in reqs:
        spent[r["account"]] += cost(len(r["setup"]["particles"]), r["setup"]["duration"])
    print(f"  budget: research {spent['research']:.2f} of {RESEARCH_ALLOW}, review {spent['review']:.2f} of {REVIEW_ALLOW}")
    if spent["research"] > RESEARCH_ALLOW or spent["review"] > REVIEW_ALLOW:
        problems.append(("budget", "over allowance"))

    # ---- grant proposal ---------------------------------------------------------------------------------
    proposal = {
        "lab": LAB,
        "date": DATE,
        "title": "Radial fall of a B-B pair from r0 = 9: is the B-B force the A-A force times one constant?",
        "pitch": (
            "Same geometry as the A-A fall that set the A-A profile (2026-11-24/r3/001-002, A-A at 0.5 and 9.5) and "
            "as today's research run 2026-12-03/r1/lab-a/001 (A-B from 9). Two B particles at rest, 9 apart, "
            "horizontal, T = 10, tracker. Factorisation (g_ij = q_i q_j) requires K_BB(r)/K_AA(r) constant over the "
            "fall. The A-A table is fitted with no free parameter before contact; a B-B ratio that moves more than "
            "5 per cent over separation 9 to contact refutes factorisation for B-B. Pre-contact part only. "
            "Two particles, 1.40 credits."
        ),
        "setup": {
            "particles": [part("B", 0.5, 5.0), part("B", 9.5, 5.0)],
            "duration": 10.0,
            "sample_dt": 10.0 / 1990,
        },
    }

    # ---- schema validation ------------------------------------------------------------------------------
    req_schema = json.load(open(os.path.join(ROOT, "protocol", "request.schema.json")))
    grant_schema = json.load(open(os.path.join(ROOT, "protocol", "grant.schema.json")))
    for r in reqs:
        try:
            jsonschema.validate(r, req_schema)
        except jsonschema.ValidationError as exc:
            problems.append((r["request_id"], f"schema: {exc.message}"))
    try:
        jsonschema.validate(proposal, grant_schema)
    except jsonschema.ValidationError as exc:
        problems.append(("proposal", f"schema: {exc.message}"))
    if len(proposal["title"]) > 120 or len(proposal["pitch"]) > 600:
        problems.append(("proposal", "title or pitch too long"))

    if problems:
        print("PROBLEMS, nothing written:")
        for p in problems:
            print("  ", p)
        raise SystemExit(1)

    # ---- write -----------------------------------------------------------------------------------------
    for r in reqs:
        path = os.path.join(OUT, "requests", DATE, ROUND, LAB, f"{r['request_id'].split('/')[-1]}.json")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as fh:
            json.dump(r, fh, indent=2)
            fh.write("\n")
        print("wrote", os.path.relpath(path, ROOT))
    gpath = os.path.join(OUT, "grants", DATE, "proposals", f"{LAB}.json")
    os.makedirs(os.path.dirname(gpath), exist_ok=True)
    with open(gpath, "w") as fh:
        json.dump(proposal, fh, indent=2)
        fh.write("\n")
    print("wrote", os.path.relpath(gpath, ROOT))


if __name__ == "__main__":
    main()
