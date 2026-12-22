"""Lab-a, round 2 (2026-12-22). Seeded random-search designs, pre-screened with the lab-a pair-sum law
(triple_additivity_2026-12-13.py, K flat below 5). Every design is a pre-registered research run.
D1 C-C pair at ~3.5 + A + B, T 3.5. Tests same-species K below 5 (repulsive/attractive), pre-contact.
D2 A-A pair at ~3.5 + B + C, T 3.5.
D3 B-B pair at ~3.5 + A + C, T 3.5.
D4 5 mixed moving particles, all pairs >= 3, law min pair >= 2.5 over T 10 (exam-length N=5).
D5 8 mixed moving particles, all pairs >= 2.5, law min pair >= 2.0 over T 1.5 (8-body pre-contact, alt layout).
Bars (all): hold if RMSE/L <= 0.012 over the window; fail if > 0.03. Seeded. Run: python3 -I design_round2_2026-12-22.py"""
import importlib.util, json, math, os, random

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
HERE = os.path.dirname(os.path.abspath(__file__))
L = 10.0


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ta = load_module("ta", os.path.join(ROOT, "labs/lab-a/analysis/triple_additivity_2026-12-13.py"))
rng = random.Random(20261222 + 2)


def min_sep_law(req):
    law = ta.run(req)
    m = float("inf")
    for t, pos in law.items():
        for i in range(len(pos)):
            for j in range(i + 1, len(pos)):
                m = min(m, math.dist(pos[i], pos[j]))
    return m


def init_min(parts):
    return min(math.dist(parts[i]["pos"], parts[j]["pos"]) for i in range(len(parts)) for j in range(i + 1, len(parts)))


def rand_vel(vmin, vmax):
    s = rng.uniform(vmin, vmax)
    a = rng.uniform(0, 2 * math.pi)
    return [round(s * math.cos(a), 3), round(s * math.sin(a), 3)]


def place(species, pair_idx, pair_sep, others_min, vmin, vmax, vmax_clip=True):
    """Pair (pair_idx) at distance pair_sep; other particles random with all pairs >= others_min."""
    for _ in range(20000):
        parts = []
        cx, cy = rng.uniform(1.0, 9.0), rng.uniform(1.0, 9.0)
        a = rng.uniform(0, 2 * math.pi)
        pos = {}
        if pair_idx is not None:
            p0 = [cx, cy]
            p1 = [cx + pair_sep * math.cos(a), cy + pair_sep * math.sin(a)]
            if not all(0.3 <= v <= 9.7 for v in p1):
                continue
            pos = {pair_idx[0]: p0, pair_idx[1]: p1}
        ok = True
        for k in range(len(species)):
            if k in pos:
                continue
            for _t in range(200):
                q = [rng.uniform(0.3, 9.7), rng.uniform(0.3, 9.7)]
                if all(math.dist(q, v) >= others_min for v in pos.values()):
                    pos[k] = q
                    break
            else:
                ok = False
                break
        if not ok:
            continue
        for k in range(len(species)):
            parts.append({"species": species[k], "pos": [round(pos[k][0], 3), round(pos[k][1], 3)], "vel": rand_vel(vmin, vmax)})
        yield parts


def search(name, species, pair_idx, pair_sep, T, dt, vmin, vmax, others_min, law_floor, tries=400):
    best = None
    cnt = 0
    for parts in place(species, pair_idx, pair_sep, others_min, vmin, vmax):
        cnt += 1
        if cnt > tries:
            break
        if init_min(parts) < others_min - 1e-9:
            continue
        req = {"setup": {"particles": parts, "duration": T, "sample_dt": dt}}
        m = min_sep_law(req)
        if m >= law_floor:
            best = (parts, m)
            break
    if best is None:
        print(name, "no candidate found in", cnt, "tries")
        return None
    parts, m = best
    print(f"{name}: init min {init_min(parts):.3f}  law min sep over T {T}: {m:.3f}  species {''.join(p['species'] for p in parts)}")
    return parts


out = {}
out["D1"] = search("D1 C-C pair 3.5 + A + B", ["C", "C", "A", "B"], (0, 1), 3.5, 3.5, 0.01, 0.1, 0.3, 3.0, 2.8)
out["D2"] = search("D2 A-A pair 4.0 + B + C", ["A", "A", "B", "C"], (0, 1), 4.0, 3.0, 0.01, 0.1, 0.3, 3.0, 2.5)
out["D3"] = search("D3 B-B pair 4.0 + A + C", ["B", "B", "A", "C"], (0, 1), 4.0, 3.0, 0.01, 0.1, 0.3, 3.0, 2.5)
out["D4"] = search("D4 N5 mixed T10", ["B", "C", "A", "A", "C"], None, None, 10.0, 0.05, 0.1, 0.3, 3.0, 2.5)
out["D5"] = search("D5 N8 mixed T1.5", ["A", "B", "C", "A", "B", "C", "A", "B"], None, None, 1.5, 0.01, 0.1, 0.3, 2.5, 2.0)
json.dump({k: v for k, v in out.items() if v is not None}, open(os.path.join(HERE, "design_round2_2026-12-22.json"), "w"), indent=1)
