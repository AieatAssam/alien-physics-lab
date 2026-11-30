"""Contact margins for planned B-B layouts on the P-0037 table, rho in {0.3505, 0.37} (worst case)."""
import math, sys
sys.path.insert(0, '/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-keystone/analysis')
import pair_scale_2026_11_30 as S

def min_sep(r0, T, m):
    rvec0 = [r0, 0.0]
    traj = S.trajectory(m, rvec0, int(round(T / S.H)))
    return min(math.hypot(d[0], d[1]) for d in traj)

plans = [('BB horiz r0 3.00 T1', 3.0, 1.0), ('BB horiz r0 3.25 T1', 3.25, 1.0), ('BB horiz r0 3.50 T1', 3.5, 1.0),
         ('BB horiz r0 3.75 T1', 3.75, 1.0), ('BB horiz r0 4.50 T1', 4.5, 1.0),
         ('AA horiz r0 3.00 T1 (s=1)', 3.0, 1.0), ('rev BB r0 2.50 T0.6', 2.5, 0.6), ('rev BB r0 2.50 T0.8', 2.5, 0.8),
         ('rev BB r0 4.00 T2.0', 4.0, 2.0), ('rev BB r0 6.00 T6', 6.0, 6.0), ('rev BB r0 9.00 T12', 9.0, 12.0),
         ('rev BB r0 5.00 T3.5', 5.0, 3.5)]
for name, r0, T in plans:
    a = min_sep(r0, T, 0.3505)
    b = min_sep(r0, T, 0.37)
    print('%-28s min_sep rho=0.3505 %.3f   rho=0.37 %.3f' % (name, a, b))
