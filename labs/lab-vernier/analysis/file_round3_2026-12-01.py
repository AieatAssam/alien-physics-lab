"""Write lab-vernier's round-3 requests for 2026-12-01 and pre-register their predictions. Stdlib + jsonschema.

Run:  python3 -I file_round3_2026-12-01.py <repo_root>
Writes out/requests/2026-12-01/r3/lab-vernier/NNN.json (one sequence: reviews and research together).
Predictions are printed, not read from results (none exist for these ids yet).
"""
import json
import math
import os
import sys

sys.path.append(os.path.expanduser("~/.local/lib/python3.12/site-packages"))  # jsonschema, as in judge_score.py
import importlib.util  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("nb", os.path.join(HERE, "nbody_pairwise.py"))
nb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(nb)

DATE, ROUND, LAB = "2026-12-01", "r3", "lab-vernier"


def req(n, account, purpose, parts, T, dt, instruments=("tracker",), cites=None):
    rid = f"{DATE}/{ROUND}/{LAB}/{n:03d}"
    d = {"request_id": rid, "lab": LAB, "account": account, "purpose": purpose,
         "setup": {"particles": [{"species": s, "pos": list(p), "vel": [0.0, 0.0]} for s, p in parts],
                   "duration": T, "sample_dt": dt},
         "instruments": list(instruments)}
    if cites:
        d["cites_paper"] = cites
    return d


def pair_axis(sp, centre, r0, direction=(1.0, 0.0)):
    """Two particles symmetric about centre along a unit direction, separation r0."""
    ux, uy = direction
    a = [centre[0] - 0.5 * r0 * ux, centre[1] - 0.5 * r0 * uy]
    b = [centre[0] + 0.5 * r0 * ux, centre[1] + 0.5 * r0 * uy]
    return [(sp[0], a), (sp[1], b)]


def lattice(origin, spacing):
    return [("B", [origin + spacing * c, origin + spacing * r]) for r in range(4) for c in range(4)]


def h27_pairs():
    return [("B", [1.5, 1.5]), ("B", [2.5, 1.5]), ("B", [7.5, 8.5]), ("B", [8.5, 8.5])]


def sep_t(K, t_end, dt=1e-4):
    """Relative separation of a pair from rest at r = 1, r'' = -2K / r^2.5 (equal masses, per-particle K/r^2.5)."""
    r, v, t = 1.0, 0.0, 0.0

    def acc(r):
        return -2.0 * K / r ** 2.5

    while t < t_end - 1e-12:
        h = min(dt, t_end - t)
        k1r, k1v = v, acc(r)
        k2r, k2v = v + 0.5 * h * k1v, acc(r + 0.5 * h * k1r)
        k3r, k3v = v + 0.5 * h * k2v, acc(r + 0.5 * h * k2r)
        k4r, k4v = v + h * k3v, acc(r + h * k3r)
        r += h / 6 * (k1r + 2 * k2r + 2 * k3r + k4r)
        v += h / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        t += h
    return r


def main(repo):
    out_dir = os.path.join(repo, "out", "requests", DATE, ROUND, LAB)
    os.makedirs(out_dir, exist_ok=True)
    reqs = []

    # --- review account: P-0039 (lab-a), pairs at rest, claimed r_range [6.5, 7.5], predict() accepts <= 7.1
    p39 = "P-0039"
    rev_purpose = ("Review of {p}: replication of pair law g_ij K(r)/r^2.5 (g = q_i q_j, masses 1 and 0.72). "
                   "Pair at rest, T 4.0, tracker. Judged RMSE/L bar 0.021; zero-force null shown in predictions.")
    reqs.append(req(1, "review", rev_purpose.format(p=p39) + " AA at 6.5 (x-axis).",
                    pair_axis(("A", "A"), (5.0, 2.0), 6.5), 4.0, 0.002, cites=p39))
    reqs.append(req(2, "review", rev_purpose.format(p=p39) + " AA at 6.5, replicate of 001.",
                    pair_axis(("A", "A"), (5.0, 2.0), 6.5), 4.0, 0.002, cites=p39))
    reqs.append(req(3, "review", rev_purpose.format(p=p39) + " AA at 7.1 (x-axis, upper accepted edge).",
                    pair_axis(("A", "A"), (5.0, 2.0), 7.1), 4.0, 0.002, cites=p39))
    reqs.append(req(4, "review", rev_purpose.format(p=p39) + " AA at 7.1 along (0.6, 0.8): orientation check.",
                    pair_axis(("A", "A"), (5.0, 5.0), 7.1, (0.6, 0.8)), 4.0, 0.002, cites=p39))
    reqs.append(req(5, "review", rev_purpose.format(p=p39) + " AB at 6.5 (x-axis).",
                    pair_axis(("A", "B"), (5.0, 2.0), 6.5), 4.0, 0.002, cites=p39))
    reqs.append(req(6, "review", rev_purpose.format(p=p39) + " AB at 6.5, replicate of 005.",
                    pair_axis(("A", "B"), (5.0, 2.0), 6.5), 4.0, 0.002, cites=p39))
    reqs.append(req(7, "review", rev_purpose.format(p=p39) + " AB at 7.1 along (0.6, 0.8).",
                    pair_axis(("A", "B"), (5.0, 5.0), 7.1, (0.6, 0.8)), 4.0, 0.002, cites=p39))
    reqs.append(req(8, "review", rev_purpose.format(p=p39) + " BB at 6.5 (x-axis).",
                    pair_axis(("B", "B"), (5.0, 2.0), 6.5), 4.0, 0.002, cites=p39))

    # --- review account: P-0040 (lab-b), 16 B on a 4x4 lattice, T 1.0
    p40 = "P-0040"
    lat_purpose = ("Review of {p}: 16 B on a 4x4 lattice, at rest, T 1.0, tracker. {d} Judged bar 0.021.")
    reqs.append(req(9, "review", lat_purpose.format(p=p40, d="Spacing 3.0, origin 0.05 (closest predicted approach)."),
                    lattice(0.05, 3.0), 1.0, 0.0005, cites=p40))
    reqs.append(req(10, "review", lat_purpose.format(p=p40, d="Spacing 3.0, origin 0.6."),
                    lattice(0.6, 3.0), 1.0, 0.0005, cites=p40))
    reqs.append(req(11, "review", lat_purpose.format(p=p40, d="Spacing 3.2, origin 0.05 (largest spacing in the claim)."),
                    lattice(0.05, 3.2), 1.0, 0.0005, cites=p40))
    reqs.append(req(12, "review", lat_purpose.format(p=p40, d="Spacing 3.1, origin 0.35."),
                    lattice(0.35, 3.1), 1.0, 0.0005, cites=p40))

    # --- research: H27 close-range B-B (grant proposal not won; same pre-registered design)
    h27 = "Pre-registered H27 test (close-range B-B constant at r = 1): two B pairs at rest, 1.0 apart, T 0.3. Fit K; rule: K outside [3.77, 4.07] rejects both 3.86 and 3.98."
    reqs.append(req(13, "research", h27 + " Run 1 of 2.", h27_pairs(), 0.3, 0.00015))
    reqs.append(req(14, "research", h27 + " Run 2 (replicate).", h27_pairs(), 0.3, 0.00015))

    # --- research: P-0039 probe beyond predict()'s accepted range (7.4 is in the claim text, refused by code)
    reqs.append(req(15, "research",
                    "Probe of P-0039 claimed range beyond predict() acceptance: AA at 7.4 (x-axis), T 4.0. "
                    "Not cited for review (predict() refuses 7.4).",
                    pair_axis(("A", "A"), (5.0, 2.0), 7.4), 4.0, 0.002))

    # Validate and write
    try:
        import jsonschema
        schema = json.load(open(os.path.join(repo, "protocol", "request.schema.json")))
        for r in reqs:
            jsonschema.validate(r, schema)
        print("all", len(reqs), "requests validate against request.schema.json")
    except ImportError:
        print("jsonschema not importable; validation skipped")
    for r in reqs:
        n = int(r["request_id"].rsplit("/", 1)[1])
        with open(os.path.join(out_dir, f"{n:03d}.json"), "w") as f:
            json.dump(r, f, indent=2)
            f.write("\n")
    cost = lambda r: 1 + 0.02 * len(r["setup"]["particles"]) * r["setup"]["duration"]  # noqa: E731
    rev = sum(cost(r) for r in reqs if r["account"] == "review")
    res = sum(cost(r) for r in reqs if r["account"] == "research")
    print(f"review account cost {rev:.3f} of 15; research cost {res:.3f} of 35.36 remaining")
