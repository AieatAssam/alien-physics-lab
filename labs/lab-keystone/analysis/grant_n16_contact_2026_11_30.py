"""Contact check for candidate N=16 grant layouts (lab-keystone, 2026-11-30). Uses pairsum.simulate (P-0036 pair law, numpy-free)."""
import math, sys
sys.path.insert(0, '/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-keystone/analysis')
import pairsum as P

def lattice(spacing, origin):
    pos = []
    for j in range(4):
        for i in range(4):
            pos.append([origin + spacing * i, origin + spacing * j])
    return pos

def min_sep_traj(sp, pos, vel, T, dt, kscale):
    traj = P.simulate(sp, pos, vel, T, dt, h=1e-3, kscale=kscale)
    m = 1e9
    for frame in traj:
        for a in range(len(frame)):
            for b in range(a + 1, len(frame)):
                m = min(m, math.dist(frame[a], frame[b]))
    return m

CANDS = {
    'ACchess_s3': ('AC', 3.0, 0.5),
    'ABC_rows_s3': ('ABC', 3.0, 0.5),
    'ABC_rows_s2.8': ('ABC', 2.8, 0.6),
}
PATTERNS = {
    'AC': lambda i, j: 'A' if (i + j) % 2 == 0 else 'C',
    'ABC': lambda i, j: 'ABC'[(i + 2 * j) % 3],
}
if __name__ == '__main__':
    for name, (pat, sp_, o) in CANDS.items():
        species = [PATTERNS[pat](i, j) for j in range(4) for i in range(4)]
        pos = lattice(sp_, o)
        vel = [[0.0, 0.0]] * 16
        for ks in (0.94, 1.0, 1.10):
            m = min_sep_traj(species, pos, vel, 2.0, 0.01, ks)
            print(name, ''.join(species), 'k=%.2f min_sep(T<=2)=%.3f' % (ks, m))
