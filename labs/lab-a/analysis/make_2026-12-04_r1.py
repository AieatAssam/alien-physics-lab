#!/usr/bin/env python3
"""Plumbline (lab-a), round 1, 2026-12-04: C-side pair requests and one grant proposal.

Pre-registered predictions (mass-aware model; K = P-0037/P-0029 node table; m_A 1, m_B 0.72, m_C 0.42):
  g_AC = -0.50 (repulsive), g_BC = -0.25 (repulsive), g_CC = +0.28 (attractive, round-1 fit of the 2026-11-25 species falls).
  Mass-free checks: a_C(AC)/a_C(BC) = g_AC/g_BC = 2.00 (same particle C, same K, so masses cancel);
                    a_C(CC)/a_C(AC) = g_CC/g_AC = -0.56 (sign: attraction vs repulsion).
Runs: r0 = 6 (inside the table range 5..9), N = 2, tracker, dt 0.005.
  001 C-C horizontal, T 2 (stops before separation 5, below which the table is withdrawn)
  002 C-C diagonal, replicate of 001
  003 A-C horizontal, T 3 (repulsive, C reaches separation about 7.4)
  004 A-C diagonal, replicate of 003
  005 B-C horizontal, T 3
  006 B-C diagonal, replicate of 005
Research account, cost 1 + 0.02 * 2 * T.
Grant proposal (round 1 only): equilateral A-B-C triangle, side 5, at rest, T 10.
"""
import json
import math
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parents[4]  # out/labs/lab-a/analysis -> repo root (out/ is under it)
DATE = "2026-12-04"
REQ_DIR = ROOT / "out" / "requests" / DATE / "r1" / "lab-a"
GRANT_DIR = ROOT / "out" / "grants" / DATE / "proposals"
SCHEMA_REQ = json.loads((ROOT / "protocol" / "request.schema.json").read_text())
SCHEMA_GRANT = json.loads((ROOT / "protocol" / "grant.schema.json").read_text())

L = 10.0
R0 = 6.0
DT = 0.005


def pair_h(sp0, sp1, r0=R0):
    c = L / 2
    return [{"species": sp0, "pos": [c - r0 / 2, c], "vel": [0.0, 0.0]},
            {"species": sp1, "pos": [c + r0 / 2, c], "vel": [0.0, 0.0]}]


def pair_d(sp0, sp1, r0=R0):
    c = L / 2
    off = r0 / 2 / math.sqrt(2)
    return [{"species": sp0, "pos": [c - off, c - off], "vel": [0.0, 0.0]},
            {"species": sp1, "pos": [c + off, c + off], "vel": [0.0, 0.0]}]


def req(idx, particles, T, purpose):
    rid = f"{DATE}/r1/lab-a/{idx:03d}"
    doc = {
        "request_id": rid,
        "lab": "lab-a",
        "account": "research",
        "purpose": purpose,
        "setup": {"particles": particles, "duration": T, "sample_dt": DT},
        "instruments": ["tracker"],
    }
    return doc


def main():
    REQ_DIR.mkdir(parents=True, exist_ok=True)
    GRANT_DIR.mkdir(parents=True, exist_ok=True)
    runs = [
        (1, pair_h("C", "C"), 2.0, "C-C horizontal at rest, r0 = 6, T 2. Attraction g_CC (predicted +0.28) on C, same geometry as the B-B and A-A falls. Mass-free check vs A-C: a_C(CC)/a_C(AC) = -0.56."),
        (2, pair_d("C", "C"), 2.0, "C-C diagonal replicate of 001 at r0 = 6, T 2. Orientation check."),
        (3, pair_h("A", "C"), 3.0, "A-C horizontal at rest, r0 = 6, T 3. Repulsive (g_AC predicted -0.50). Tests C coupling to A; with 005 gives a_C(AC)/a_C(BC) = 2.00 (mass-free)."),
        (4, pair_d("A", "C"), 3.0, "A-C diagonal replicate of 003, r0 = 6, T 3."),
        (5, pair_h("B", "C"), 3.0, "B-C horizontal at rest, r0 = 6, T 3. Repulsive (g_BC predicted -0.25). Mass-free ratio vs 003 on the same particle C."),
        (6, pair_d("B", "C"), 3.0, "B-C diagonal replicate of 005, r0 = 6, T 3."),
    ]
    written = []
    for idx, parts, T, purpose in runs:
        doc = req(idx, parts, T, purpose)
        jsonschema.validate(doc, SCHEMA_REQ)
        p = REQ_DIR / f"{idx:03d}.json"
        p.write_text(json.dumps(doc, indent=2) + "\n")
        written.append((p.name, 1 + 0.02 * len(parts) * T))

    tri = [
        {"species": "A", "pos": [2.0, 2.0], "vel": [0.0, 0.0]},
        {"species": "B", "pos": [7.0, 2.0], "vel": [0.0, 0.0]},
        {"species": "C", "pos": [4.5, 2.0 + 5 * math.sqrt(3) / 2], "vel": [0.0, 0.0]},
    ]
    proposal = {
        "lab": "lab-a",
        "date": DATE,
        "title": "Three-species triangle at rest: does the pair law add across A, B and C?",
        "pitch": ("Equilateral A-B-C triangle, side 5, all at rest, T 10, tracker. The pair law with masses "
                  "m_A 1, m_B 0.72, m_C 0.42 and couplings g_AB 0.50, g_AC -0.50, g_BC -0.25 (A-B attractive, "
                  "C repelled by both) predicts the three trajectories with no free parameter. Pass: judged "
                  "RMSE/L at most 0.007 on all three particles. Fail: a larger error means pairwise additivity "
                  "across species, or the C law, is wrong at this geometry. Three particles, 1.6 credits."),
        "setup": {"particles": tri, "duration": 10.0, "sample_dt": 0.01},
    }
    jsonschema.validate(proposal, SCHEMA_GRANT)
    (GRANT_DIR / "lab-a.json").write_text(json.dumps(proposal, indent=2) + "\n")
    for name, cost in written:
        print(f"{name} estimated cost {cost:.2f}")
    print("total research estimate", round(sum(c for _, c in written), 2))
    print("proposal", GRANT_DIR / "lab-a.json")


if __name__ == "__main__":
    main()
