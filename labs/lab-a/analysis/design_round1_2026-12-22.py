"""Lab-a, round 1 (2026-12-22). Random-search designs, pre-screened with the lab-a pair-sum law (and P-0050 for review runs).
A) grant main event: 5 mixed moving particles, all initial pair distances >= 3.0, law minimum pair separation over t <= 3.5 >= 3.0.
B) research: 4 mixed moving particles, same screen.
C) review of P-0050 (account review, cites P-0050): in-domain (N 2/3/4, A/B/C, all initial pair distances in [5.1, 8.9]),
   clean under P-0050's own predict() over the full run (min pair separation >= 2.5), speeds 0.1-0.4, T 30.
Seeded. Run: python3 -I design_round1_2026-12-22.py  (prints candidates; writes design_round1_2026-12-22.json)"""
import importlib.util, json, math, os, random

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
HERE = os.path.dirname(os.path.abspath(__file__))


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ta = load_module("ta", os.path.join(ROOT, "labs/lab-a/analysis/triple_additivity_2026-12-13.py"))
p50 = load_module("p50", os.path.join(ROOT, "papers/P-0050/model.py"))
rng = random.Random(20261222)


def min_pair_sep(samples_pos):
    """samples_pos: list of [[x,y],...] per sample. Minimum pairwise distance over all samples."""
    m = float("inf")
    for pos in samples_pos:
        for i in range(len(pos)):
            for j in range(i + 1, len(pos)):
                m = min(m, math.dist(pos[i], pos[j]))
    return m


def make_setup(species, lo, hi, dmin, dmax, speed_lo, speed_hi, T, dt):
    n = len(species)
    for _ in range(100000):
        pts = [[rng.uniform(lo, hi), rng.uniform(lo, hi)] for _ in range(n)]
        ok = all(dmin <= math.dist(pts[i], pts[j]) <= dmax for i in range(n) for j in range(i + 1, n))
        if ok:
            break
    else:
        return None
    parts = []
    for s, p in zip(species, pts):
        sp = rng.uniform(speed_lo, speed_hi)
        th = rng.uniform(0, 2 * math.pi)
        parts.append({"species": s, "pos": [round(p[0], 3), round(p[1], 3)],
                      "vel": [round(sp * math.cos(th), 3), round(sp * math.sin(th), 3)]})
    return {"particles": parts, "duration": T, "sample_dt": dt}


def law_positions(setup):
    req = {"setup": setup}
    out = ta.run(req)
    return list(out.values())


def p50_positions(setup):
    return [[p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in p50.predict(setup)]


def best_of(n_cand, make, score, keep):
    best = None
    for _ in range(n_cand):
        s = make()
        if s is None:
            continue
        v = score(s)
        if v is not None and (best is None or v > best[0]):
            best = (v, s)
    return best


# A) grant: 5 mixed, pre-contact screen
SPECIES_A = ["B", "C", "A", "A", "C"]  # mixed, all species, two A and two C
gA = best_of(
    120,
    lambda: make_setup(SPECIES_A, 0.5, 9.5, 3.0, 9.0, 0.1, 0.3, 3.5, 0.01),
    lambda s: (lambda m: m if m >= 3.0 else None)(min_pair_sep(law_positions(s))),
    None,
)
print("A grant N=5 pre-contact: min law pair separation", round(gA[0], 3) if gA else None)
if gA:
    print(json.dumps(gA[1]))

# B) research: 4 mixed, pre-contact
SPECIES_B = ["A", "B", "C", "B"]
gB = best_of(
    120,
    lambda: make_setup(SPECIES_B, 0.5, 9.5, 3.0, 9.0, 0.1, 0.3, 3.5, 0.01),
    lambda s: (lambda m: m if m >= 3.0 else None)(min_pair_sep(law_positions(s))),
    None,
)
print("B research N=4 pre-contact: min law pair separation", round(gB[0], 3) if gB else None)
if gB:
    print(json.dumps(gB[1]))

# C) P-0050 review designs, in domain and clean under P-0050 predict()
def clean_score(setup):
    m = min_pair_sep(p50_positions(setup))
    return m if m >= 2.5 else None

REVIEW = {}
for n, species in [(4, ["A", "B", "C", "A"]), (3, ["A", "B", "C"]), (2, ["B", "A"])]:
    lo_s, hi_s = (0.1, 0.4) if n >= 3 else (0.2, 0.5)
    g = best_of(
        25,
        lambda: make_setup(species, 0.3, 9.7, 5.1, 8.9, lo_s, hi_s, 30.0, 0.05),
        clean_score,
        None,
    )
    REVIEW[n] = g
    print(f"C review N={n} clean (P-0050 min sep over T30):", round(g[0], 3) if g else None)
    if g:
        print(json.dumps(g[1]))

out = {"A_grant_N5": gA[1] if gA else None, "B_research_N4": gB[1] if gB else None,
       "C_review": {str(k): (v[1] if v else None) for k, v in REVIEW.items()}}
json.dump(out, open(os.path.join(HERE, "design_round1_2026-12-22.json"), "w"), indent=1)
