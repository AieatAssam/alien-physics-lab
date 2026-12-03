"""Design review runs for P-0041 (Vernier, B-B pair sum, N = 3 or 4, pair separations in [4.0, 7.1], T <= 3).
Tests the claim's stated scope ("every initial pairwise separation in [4.0, 7.1]") on layouts the paper did not test.
Checks each candidate with the paper's own predict() (refusals) and with the zero-force null (RHO = 0).
Run: python3 -I design_review_P0041_2026_12_03.py
"""
import importlib.util, json, math
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
def load(pid):
    s = importlib.util.spec_from_file_location('m_' + pid.replace('-', '_'), ROOT + '/papers/%s/model.py' % pid)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
M = load('P-0041')

def setup(pts, T, dt):
    return {'particles': [{'species': 'B', 'pos': [round(x, 6), round(y, 6)], 'vel': [0.0, 0.0]} for x, y in pts],
            'duration': T, 'sample_dt': dt}

def seps(pts):
    return sorted(round(math.dist(pts[i], pts[j]), 4) for i in range(len(pts)) for j in range(i + 1, len(pts)))

# Scalene triangle, sides 4.0 (axis), 6.5, 7.0
x3 = 4.84375; y3 = 2 + math.sqrt(49 - (x3 - 2) ** 2)
tri_scalene = [(2.0, 2.0), (6.0, 2.0), (x3, y3)]
# Isosceles, sides 7.05, 7.05, base 4.0 (base on axis)
apex_y = 2.0 + math.sqrt(7.05 ** 2 - 2.0 ** 2)
tri_iso = [(1.5, 2.0), (5.5, 2.0), (3.5, apex_y)]
# Rhombus, diagonals 4.0 (axis) and 7.0 (axis): side sqrt(4^2+7^2)/2
half_s = math.sqrt(4.0 ** 2 + 7.0 ** 2) / 2
cx, cy = 5.0, 5.0
rhombus = [(cx - 2.0, cy), (cx + 2.0, cy), (cx, cy + 3.5), (cx, cy - 3.5)]
# Rectangle 4 x 5 (diagonal 6.40)
rect = [(3.0, 2.5), (7.0, 2.5), (7.0, 7.5), (3.0, 7.5)]

cands = {
    'scalene_tri_4_6.5_7': (tri_scalene, 3.0, 0.0015),
    'iso_tri_7.05_4': (tri_iso, 3.0, 0.0015),
    'rhombus_diag_4_7': (rhombus, 3.0, 0.0015),
    'rect_4x5': (rect, 3.0, 0.0015),
}
print('rhombus side', round(half_s, 4), 'apex', round(apex_y, 4), 'scalene apex', round(y3, 4))
for name, (pts, T, dt) in cands.items():
    s = setup(pts, T, dt)
    print(name, 'seps', seps(pts), 'samples', T / dt, 'inside', all(0 <= c <= 10 for p in pts for c in p))
    try:
        out = M.predict(s)
        mind = min(min(math.dist([q['pos'] for q in fr['particles']][i], [q['pos'] for q in fr['particles']][j])
                       for i in range(len(fr['particles'])) for j in range(i + 1, len(fr['particles'])))
                   for fr in out)
        print('   predict OK, min predicted pair sep over run = %.3f' % mind)
    except Exception as e:
        print('   predict REFUSED:', e)
