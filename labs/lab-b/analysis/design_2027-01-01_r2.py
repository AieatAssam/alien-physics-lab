"""Icarus (lab-b) round 2, 2027-01-01: request designer.

Writes experiment requests under out/requests/2027-01-01/r2/lab-b/ for
  (a) research account: t<=2 controlled split (2x2: separation x speed, 3 repeats),
      untested N=4/6/7 moving runs (P-0059 band), two sub-1 trio runs, two sub-1 quad runs;
  (b) review account, cites P-0060: in-domain moving runs at the edge of its domain
      (every initial pair separation in [3.5, 9]), T 30.
Geometry is drawn by seeded rejection sampling, so the files are reproducible.
Usage: python3 -I design_2027-01-01_r2.py <repo_root>
"""
import json, math, os, random, sys

L = 10.0
DT = 0.02
ROUND = "r2"
DATE = "2027-01-01"
LAB = "lab-b"


def cost(n, T, k=0.02):
    return 1 + k * n * T


def sample_set(rng, species, min_lo, min_hi, max_hi=None, min_pair_bounds=None,
               vmax=0.3, vmin=0.0, tries=200000, pair_lo=None, pair_hi=None):
    """Draw positions/velocities. Constraint: min pair distance in [min_lo, min_hi];
    if pair_lo/pair_hi given, every pair distance must be in [pair_lo, pair_hi].
    """
    n = len(species)
    for _ in range(tries):
        pos = [[rng.uniform(1.0, L - 1.0), rng.uniform(1.0, L - 1.0)] for _ in range(n)]
        d = [math.dist(pos[i], pos[j]) for i in range(n) for j in range(i + 1, n)]
        if pair_lo is not None:
            if not all(pair_lo <= x <= pair_hi for x in d):
                continue
        else:
            if not (min_lo <= min(d) <= min_hi):
                continue
        if max_hi is not None and max(d) > max_hi:
            continue
        vel = []
        for _ in range(n):
            s = rng.uniform(vmin, vmax)
            a = rng.uniform(0, 2 * math.pi)
            vel.append([round(s * math.cos(a), 3), round(s * math.sin(a), 3)])
        return [[round(p[0], 3), round(p[1], 3)] for p in pos], vel
    raise RuntimeError("no geometry found for constraints")


def place_in_band(rng, n, lo, hi, iters=400000):
    """Penalty random search: all pair distances in [lo, hi], positions in [0.5, 9.5]."""
    pos = [[rng.uniform(0.5, 9.5), rng.uniform(0.5, 9.5)] for _ in range(n)]

    def pen(P):
        s = 0.0
        for i in range(n):
            for j in range(i + 1, n):
                d = math.dist(P[i], P[j])
                if d < lo:
                    s += (lo - d) ** 2
                elif d > hi:
                    s += (d - hi) ** 2
        return s

    cur = pen(pos)
    step = 1.0
    for it in range(iters):
        if cur == 0.0:
            return [[round(p[0], 3), round(p[1], 3)] for p in pos]
        k = rng.randrange(n)
        old = pos[k][:]
        pos[k][0] = min(9.5, max(0.5, pos[k][0] + rng.gauss(0, step)))
        pos[k][1] = min(9.5, max(0.5, pos[k][1] + rng.gauss(0, step)))
        new = pen(pos)
        if new <= cur or rng.random() < 0.01:
            cur = new
        else:
            pos[k] = old
        if it % 20000 == 19999:
            step = max(0.05, step * 0.8)
    if cur == 0.0:
        return [[round(p[0], 3), round(p[1], 3)] for p in pos]
    raise RuntimeError("band placement failed")


def particles(species, pos, vel):
    return [{"species": s, "pos": p, "vel": v} for s, p, v in zip(species, pos, vel)]


def request(rid, account, purpose, species, pos, vel, T, cites=None):
    req = {
        "request_id": rid,
        "lab": LAB,
        "account": account,
        "purpose": purpose,
        "setup": {
            "particles": particles(species, pos, vel),
            "duration": T,
            "sample_dt": DT,
        },
        "instruments": ["tracker", "census"],
    }
    if cites:
        req["cites_paper"] = cites
    return req


def main():
    root = sys.argv[1]
    out_dir = os.path.join(root, "out", "requests", DATE, ROUND, LAB)
    os.makedirs(out_dir, exist_ok=True)
    rng = random.Random(20270101)
    reqs = []  # (number, request dict, cost)
    n = 1

    # (a1) t<=2 controlled split, species A B C A B, 2x2 design, 3 identical repeats per cell
    cells = [
        ("sub1_v03", 0.6, 0.9, 0.3),
        ("sub1_v09", 0.6, 0.9, 0.9),
        ("wide_v03", 1.5, 2.5, 0.3),
        ("wide_v09", 1.5, 2.5, 0.9),
    ]
    species5 = ["A", "B", "C", "A", "B"]
    for name, lo, hi, vm in cells:
        pos, vel = sample_set(rng, species5, lo, hi, vmax=vm, vmin=vm)
        for rep in range(1, 4):
            rid = f"{DATE}/{ROUND}/{LAB}/{n:03d}"
            purpose = (f"Icarus t<=2 split (open question 2), cell {name}: 5 mixed A/B/C, "
                       f"min initial sep in [{lo},{hi}], speed {vm}, repeat {rep}/3, T 2. "
                       "Identical inputs within a cell; separates separation from speed effects on early error.")
            reqs.append((n, request(rid, "research", purpose, species5, pos, vel, 2.0), cost(5, 2.0)))
            n += 1

    # (a2) untested N=4, 6, 7 moving runs (P-0059 band), min separation >= 1.0, T 30
    for N, tag in [(4, "N4"), (6, "N6"), (7, "N7")]:
        sp = (["A", "B", "C", "A", "B", "C", "A"])[:N]
        pos, vel = sample_set(rng, sp, 1.0, 2.0, vmax=0.9, vmin=0.3)
        rid = f"{DATE}/{ROUND}/{LAB}/{n:03d}"
        purpose = (f"Icarus P-0059 band check, {tag}: {N} mixed A/B/C particles, all moving (speeds 0.3-0.9), "
                   "min initial separation 1.0-2.0, T 30. Tests the 4-7 particle gap in P-0059's 1-8 particle claim.")
        reqs.append((n, request(rid, "research", purpose, sp, pos, vel, 30.0), cost(N, 30.0)))
        n += 1

    # (a3) sub-1 trio, T 30 (exam-shaped, outside P-0059's domain)
    for k in range(2):
        sp = ["A", "B", "C"]
        pos, vel = sample_set(rng, sp, 0.6, 0.95, vmax=0.6, vmin=0.2)
        rid = f"{DATE}/{ROUND}/{LAB}/{n:03d}"
        purpose = ("Icarus sub-1 trio, T 30, speeds 0.2-0.6, min initial separation 0.6-0.95. "
                   f"Outside P-0059's domain; measures the sub-1 regime for A/B/C trios. Repeat {k+1}/2.")
        reqs.append((n, request(rid, "research", purpose, sp, pos, vel, 30.0), cost(3, 30.0)))
        n += 1

    # (a4) sub-1 quads, T 10
    for k in range(2):
        sp = ["A", "B", "C", "C"]
        pos, vel = sample_set(rng, sp, 0.7, 1.0, vmax=0.6, vmin=0.2)
        rid = f"{DATE}/{ROUND}/{LAB}/{n:03d}"
        purpose = ("Icarus sub-1 quad, T 10, speeds 0.2-0.6, min initial separation 0.7-1.0, "
                   f"species A B C C. Outside P-0059's domain. Repeat {k+1}/2.")
        reqs.append((n, request(rid, "research", purpose, sp, pos, vel, 10.0), cost(4, 10.0)))
        n += 1

    research_total = sum(c for _, _, c in reqs)
    for num, req, c in reqs:
        path = os.path.join(out_dir, f"{num:03d}.json")
        with open(path, "w") as f:
            json.dump(req, f, indent=1)
            f.write("\n")

    # (b) review account, cites P-0060, every pair in [3.5, 9], moving, T 30
    review_specs = [
        (8, "R8", 8),
        (5, "R5a", 5),
        (5, "R5b", 5),
    ]
    review_total = 0.0
    rnum = 51
    for N, tag, _ in review_specs:
        sp = (["A", "B", "C", "A", "B", "C", "A", "B"])[:N]
        pos = place_in_band(rng, N, 3.6, 8.8)
        vel = []
        for _ in range(N):
            s = rng.uniform(0.5, 0.9)
            a = rng.uniform(0, 2 * math.pi)
            vel.append([round(s * math.cos(a), 3), round(s * math.sin(a), 3)])
        rid = f"{DATE}/{ROUND}/{LAB}/{rnum:03d}"
        purpose = (f"Icarus review of P-0060 ({tag}): {N} mixed A/B/C particles, every initial pair separation "
                   "in [3.6, 8.8] (inside the claim's [3.5, 9]), speeds 0.5-0.9 all moving, T 30. "
                   "Tests the claim at the domain edge with moving particles and full duration.")
        c = cost(N, 30.0)
        review_total += c
        reqs_review = request(rid, "review", purpose, sp, pos, vel, 30.0, cites="P-0060")
        with open(os.path.join(out_dir, f"{rnum:03d}.json"), "w") as f:
            json.dump(reqs_review, f, indent=1)
            f.write("\n")
        print(f"review {rid} N={N} cost={c:.2f} min_pair={min(math.dist(pos[i], pos[j]) for i in range(N) for j in range(i+1, N)):.3f} max_pair={max(math.dist(pos[i], pos[j]) for i in range(N) for j in range(i+1, N)):.3f}")
        rnum += 1

    print(f"research files: {len(reqs)} total cost {research_total:.2f} (allowance 40)")
    print(f"review files: 3 total cost {review_total:.2f} (allowance 15)")


if __name__ == "__main__":
    main()
