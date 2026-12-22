"""Lab-a, round 3 (2026-12-22). Long-duration A/B-only designs, pair separations in [3, 10] at t=0.
Question: does the lab-a pair-sum law (A,B only, no C) hold over T 20-30 with moving particles, or do
encounters below ~3 break it? Species list {A,B} means no C-C pair can appear in the design.
Seeded (seed 2026122), rejection-sampled. Cost = 1 + 0.02*N*T (k=0.02). Run: python3 -I design_round3_2026-12-22.py"""
import json, math, os, random

OUT = "/home/runner/work/alien-physics-lab/alien-physics-lab/out/requests/2026-12-22/r3/lab-a"
DESIGNS = [
    # id, species list, duration
    ("001", ["A", "B", "A", "B", "A"], 20.0),
    ("002", ["A", "B", "A", "B", "A"], 20.0),   # repeat of 001 (same seed-set entry)
    ("003", ["B", "A", "B", "A"], 30.0),
    ("004", ["B", "A", "B", "A"], 30.0),         # repeat of 003
    ("005", ["A", "B", "A", "B", "A", "B", "A", "B"], 20.0),
]
SEEDS = {"001": 2026122001, "003": 2026122003, "005": 2026122005}
L = 10.0; RMIN, RMAX = 3.0, 10.0


def sample(rng, species):
    while True:
        pos = [[rng.uniform(0.5, 9.5), rng.uniform(0.5, 9.5)] for _ in species]
        ds = [math.dist(pos[i], pos[j]) for i in range(len(pos)) for j in range(i + 1, len(pos))]
        if min(ds) >= RMIN and max(ds) <= RMAX:
            break
    vel = []
    for _ in species:
        s = rng.uniform(0.1, 0.3); th = rng.uniform(0, 2 * math.pi)
        vel.append([round(s * math.cos(th), 4), round(s * math.sin(th), 4)])
    return [{"species": sp, "pos": [round(p[0], 4), round(p[1], 4)], "vel": v}
            for sp, p, v in zip(species, pos, vel)]


def main():
    made = {}
    for did, sp, T in DESIGNS:
        base = did if did in SEEDS else {"002": "001", "004": "003"}[did]
        if base not in made:
            made[base] = sample(random.Random(SEEDS[base]), sp)
        parts = made[base]
        if did in ("002", "004"):
            parts = made[base]  # identical repeat
        req = {
            "request_id": f"2026-12-22/r3/lab-a/{did}",
            "lab": "lab-a",
            "account": "research",
            "purpose": ("A/B-only long-duration design ({} particles, T {}): pair separations in [3,10] at t=0, "
                        "moving. Tests whether the pair-sum law holds beyond the pre-contact window. "
                        "Pre-registered: full-run RMSE/L <= 0.02 holds, > 0.05 fails. "
                        "{}").format(len(sp), int(T), "Repeat of {}.".format(base) if did in ("002", "004") else "Primary run."),
            "setup": {"particles": parts, "duration": T, "sample_dt": 0.05},
            "instruments": ["tracker"],
        }
        cost = 1 + 0.02 * len(sp) * T
        made.setdefault("_cost", 0.0)
        made["_cost"] += cost
        with open(os.path.join(OUT, f"{did}.json"), "w") as f:
            json.dump(req, f, indent=2)
        ds = [math.dist(a["pos"], b["pos"]) for i, a in enumerate(parts) for b in parts[i + 1:]]
        print(did, "N", len(sp), "T", T, "cost", round(cost, 2), "pair range", round(min(ds), 2), round(max(ds), 2))
    print("total cost", round(made["_cost"], 2))


if __name__ == "__main__":
    main()
