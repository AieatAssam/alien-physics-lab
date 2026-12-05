"""Design check for round 3 (2026-12-05), lab-keystone: moving-particle tests of at-rest pair laws.

Predictions use the P-0040 integrator (N-body pairwise sum, K table shared with P-0037) with
RHO = 0.3505 for B (pair-sum scale, fit on 2026-12-04 grant run) and RHO = 1.0 for A (the P-0037 table).
Species A-B have no validated scale at r 6 (not predicted). Writes design_moving_2026_12_05.json.
Usage: python3 -I design_moving_2026_12_05.py   (run from any directory)
"""
import importlib.util, json, math
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
spec = importlib.util.spec_from_file_location('p0040', ROOT + '/papers/P-0040/model.py')
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)

DT = 0.0025
DUR = 5.0
NSAMP = int(round(DUR / DT))  # 2000

def simulate(parts, rho):
    M.RHO = rho
    x = [list(map(float, p['pos'])) for p in parts]
    v = [list(map(float, p['vel'])) for p in parts]
    traj = [[list(p) for p in x]]
    mind = 1e9; maxwall = 0.0
    for _ in range(NSAMP):
        x, v = M._step(x, v, DT)
        traj.append([list(p) for p in x])
        for i in range(len(x)):
            for j in range(i + 1, len(x)):
                mind = min(mind, math.dist(x[i], x[j]))
            for c in x[i]:
                maxwall = max(maxwall, max(0.0 - c, c - 10.0))
    return traj, mind, maxwall

def pair(sp, r0, vy):
    cx, cy = 5.0, 5.0
    return [{'species': sp, 'pos': [cx - r0 / 2, cy], 'vel': [0.0, vy]},
            {'species': sp, 'pos': [cx + r0 / 2, cy], 'vel': [0.0, -vy]}]

def triangle(sp, side, speed):
    R = side / math.sqrt(3)
    out = []
    for k in range(3):
        th = math.radians(90 + 120 * k)
        pos = [5.0 + R * math.cos(th), 5.0 + R * math.sin(th)]
        vel = [-speed * math.sin(th), speed * math.cos(th)]
        out.append({'species': sp, 'pos': pos, 'vel': vel})
    return out

CANDIDATES = [
    ('B-B pair r0 6, v +/-0.8 along y', pair('B', 6.0, 0.8), 0.3505, 'pred'),
    ('A-A pair r0 6, v +/-0.8 along y', pair('A', 6.0, 0.8), 1.0, 'pred'),
    ('B-B pair r0 6, v +/-0.4 along y', pair('B', 6.0, 0.4), 0.3505, 'pred'),
    ('B-B-B triangle side 7, tangential 0.5', triangle('B', 7.0, 0.5), 0.3505, 'pred'),
    ('A-B pair r0 6, v +/-0.8 along y (no prediction)', [pair('A', 6.0, 0.8)[0], pair('B', 6.0, 0.8)[1]], None, 'descriptive'),
]

if __name__ == '__main__':
    report = []
    for name, parts, rho, kind in CANDIDATES:
        if rho is None:
            # A-B: no validated scale; only check geometry with the B-B table as a guard (contact/wall check only)
            traj, mind, maxwall = simulate(parts, 0.3505)
        else:
            traj, mind, maxwall = simulate(parts, rho)
        end = [[round(c, 4) for c in p] for p in traj[-1]]
        print('%s\n  min_sep=%.3f  max_wall_excursion=%.3f  end=%s' % (name, mind, maxwall, end))
        report.append({'name': name, 'kind': kind, 'rho': rho, 'min_sep_guard': round(mind, 4),
                       'wall_excursion': round(maxwall, 4), 'setup': {'particles': parts, 'duration': DUR, 'sample_dt': DT}})
    json.dump(report, open(__file__.replace('.py', '.json'), 'w'), indent=1)
