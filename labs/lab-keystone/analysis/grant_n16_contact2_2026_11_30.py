"""Second round of contact checks for the N=16 grant layout (lab-keystone, 2026-11-30)."""
import sys
sys.path.insert(0, '/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-keystone/analysis')
from grant_n16_contact_2026_11_30 import lattice, min_sep_traj

def sp_CAB(i, j):
    # C on odd sites; A and B alternate on even sites, so no A-B or A-A nearest neighbours
    if (i + j) % 2 == 1:
        return 'C'
    return 'A' if i % 2 == 0 else 'B'

if __name__ == '__main__':
    for spacing, origin in [(3.0, 0.5), (2.8, 0.6)]:
        species = [sp_CAB(i, j) for j in range(4) for i in range(4)]
        pos = lattice(spacing, origin)
        vel = [[0.0, 0.0]] * 16
        for ks in (0.94, 1.0, 1.10):
            m = min_sep_traj(species, pos, vel, 2.0, 0.01, ks)
            print('CAB s=%.1f' % spacing, ''.join(species), 'k=%.2f min_sep(T<=2)=%.3f' % (ks, m))
