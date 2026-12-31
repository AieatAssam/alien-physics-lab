"""Design tonight's grant layout: 8 mixed particles, all pairwise starting separations in [3.0, 8.8],
at least 4 pairs in the 3.0-3.5 band that P-0057 excludes. Seeded. Writes the layout and a pre-registered prediction.
Run: python3 -I this file."""
import importlib.util, json, math, random
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
spec = importlib.util.spec_from_file_location('m', ROOT + '/papers/P-0057/model.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.N_MAX = 8
m.DOM_LO = 2.0  # audit-only: P-0057 rejects starts below 3.5; the layout here is in the 3.0-3.5 band
rng = random.Random(20261231)
SP = ['A', 'B', 'C', 'A', 'B', 'C', 'A', 'B']
def relax(pts):
    # push pairs apart toward target spacing in [3.05, 3.45] for some pairs; keep all within disc radius 4.2 about (5,5)
    for _ in range(3000):
        for i in range(8):
            for j in range(i + 1, 8):
                dx, dy = pts[j][0] - pts[i][0], pts[j][1] - pts[i][1]
                d = math.hypot(dx, dy) or 1e-9
                if d < 3.1:
                    f = (3.1 - d) * 0.25
                    pts[i][0] -= f * dx / d; pts[i][1] -= f * dy / d
                    pts[j][0] += f * dx / d; pts[j][1] += f * dy / d
        for p in pts:
            r = math.hypot(p[0] - 5, p[1] - 5)
            if r > 4.2:
                p[0] = 5 + (p[0] - 5) * 4.2 / r; p[1] = 5 + (p[1] - 5) * 4.2 / r
    return pts
best = None
for _ in range(200):
    pts = relax([[5 + rng.uniform(-3, 3), 5 + rng.uniform(-3, 3)] for _ in range(8)])
    ds = [math.dist(pts[i], pts[j]) for i in range(8) for j in range(i + 1, 8)]
    if min(ds) >= 3.02 and max(ds) <= 8.8 and sum(1 for d in ds if d < 3.5) >= 4:
        best = pts
        break
assert best, 'no layout found'
vel = []
for _ in range(8):
    sp = rng.uniform(0.3, 0.9); th = rng.uniform(0, 2 * math.pi)
    vel.append([round(sp * math.cos(th), 4), round(sp * math.sin(th), 4)])
particles = [{'species': SP[i], 'pos': [round(best[i][0], 4), round(best[i][1], 4)], 'vel': vel[i]} for i in range(8)]
setup = {'particles': particles, 'duration': 30.0, 'sample_dt': 0.1}
ds = [math.dist(best[i], best[j]) for i in range(8) for j in range(i + 1, 8)]
out = {'setup': setup, 'min_pair_sep': round(min(ds), 3), 'max_pair_sep': round(max(ds), 3),
       'n_pairs_below_3p5': sum(1 for d in ds if d < 3.5)}
samples = m.predict(setup)
out['pred_final_positions'] = [s['pos'] for s in samples[-1]['particles']]
out['pred_t_end'] = samples[-1]['t']
json.dump(out, open(ROOT + '/out/labs/lab-keystone/analysis/prereg_grant_band3_N8_2026-12-31.json', 'w'), indent=1)
print(out['min_pair_sep'], out['max_pair_sep'], out['n_pairs_below_3p5'], out['pred_t_end'])
