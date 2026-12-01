"""Contact check for the chosen N = 8 layout 2 (research 2026-12-01/r2/lab-keystone/001): rows at y 1.5 and 8.5,
spacing 3.3, origin x 0.05. Rejected candidates (checked with the same code, 2026-12-01):
  rows y 2.5/7.5 spacing 3.0 origin 0.5 -> min sep 2.41 at T 1.5 (contact, rejected)
  rows y 2.0/8.0 spacing 3.1 origin 0.5 -> min sep 2.58 at T 1.5 (too close to contact)
  rows y 1.5/8.5 spacing 3.1 origin 0.5 -> min sep 2.59 at T 1.5
Usage: python3 -I design_N8_layout2_2026_12_01.py
"""
import importlib.util
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('score8', os.path.join(HERE, 'score_N8_2026_12_01.py'))
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)

RHO = 0.3505
T = 1.5
DT = 0.00075
xs = [0.05 + 3.3 * i for i in range(4)]
PTS = [(x, 1.5) for x in xs] + [(x, 8.5) for x in xs]

if __name__ == '__main__':
    assert all(0.0 <= x <= 10.0 and 0.0 <= y <= 10.0 for x, y in PTS)
    d0 = min(math.dist(PTS[i], PTS[j]) for i in range(len(PTS)) for j in range(i + 1, len(PTS)))
    ms = S.min_sep_over_run(PTS, RHO, DT, int(round(T / DT)))
    print('layout 2: min initial sep %.3f, min sep over T=%.1f (rho 0.3505): %.4f' % (d0, T, ms))
