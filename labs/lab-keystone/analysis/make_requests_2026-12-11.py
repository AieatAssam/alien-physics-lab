"""Round 2, 2026-12-11, lab-keystone requests.
001-006: review account, cite P-0047 (lab-c, A-C pair, claimed domain r in [4,7], 2 particles, any velocity, T<=30).
         Design: edges of the claimed separation range (4.05, 6.95), walls, co-moving and head-on motion, T 10-30.
007-012: research account. A-C pairs at separations 2.0-3.5, below P-0047's lower edge, to locate where the law fails.
Writes out/requests/2026-12-11/r2/lab-keystone/NNN.json. Run with python3 -I from the repo root.
"""
import json, math, os, sys
ROOT = sys.argv[1]
OUT = os.path.join(ROOT, 'out', 'requests', '2026-12-11', 'r2', 'lab-keystone')
os.makedirs(OUT, exist_ok=True)
K = 0.02
DT = 0.05
c30, s30 = math.cos(math.radians(30)), math.sin(math.radians(30))
c45, s45 = math.cos(math.radians(45)), math.sin(math.radians(45))

def part(sp, pos, vel):
    return {'species': sp, 'pos': [round(pos[0], 6), round(pos[1], 6)], 'vel': [round(vel[0], 6), round(vel[1], 6)]}

R = []
# 001: lower edge r=4.05, tangential, opposite velocities, T 30, A near bottom
R.append(dict(purpose='P-0047 review. Lower edge r=4.05, tangential opposite velocities 0.8, T30. Wall returns for both particles; long-duration check of moving A-C pair.',
    account='review', cites='P-0047', dur=30.0,
    parts=[part('A', (2.0, 2.0), (0.8, 0.0)), part('C', (2.0, 6.05), (-0.8, 0.0))]))
# 002: lower edge r=4.05, head-on closing at 1.5 each, T 10 (paper's own falsifier: closest approach ~2.0)
R.append(dict(purpose='P-0047 review. Head-on A-C pair from r=4.05, speed 1.5 each toward each other, T10. Paper predicts closest approach near 2.0; tests its stated falsifier.',
    account='review', cites='P-0047', dur=10.0,
    parts=[part('A', (2.0, 5.0), (1.5, 0.0)), part('C', (6.05, 5.0), (-1.5, 0.0))]))
# 003: upper edge r=6.95, oblique, both moving, T 30
p3c = (1.0 + 6.95 * c30, 1.0 + 6.95 * s30)
R.append(dict(purpose='P-0047 review. Upper edge r=6.95, oblique separation at 30 degrees, both particles moving (speeds 1.34 and 1.34), T30.',
    account='review', cites='P-0047', dur=30.0,
    parts=[part('A', (1.0, 1.0), (1.2, 0.5)), part('C', p3c, (-0.6, 1.2))]))
# 004: r=5.0, A starts 0.3 from left wall moving outward (wall reflection), T 30
R.append(dict(purpose='P-0047 review. Mid-range r=5.0 with A starting 0.3 from the left wall and moving into it; specular wall returns over T30 with both particles moving.',
    account='review', cites='P-0047', dur=30.0,
    parts=[part('A', (0.3, 7.0), (-1.0, 0.6)), part('C', (5.3, 7.0), (1.0, -0.4))]))
# 005: upper edge r=6.95, A at rest, C moving tangentially to A's line, T 30
R.append(dict(purpose='P-0047 review. Upper edge r=6.95 with A at rest and C moving at 1.5 perpendicular to the line of centres, T30. Tests the force on a particle that starts at rest.',
    account='review', cites='P-0047', dur=30.0,
    parts=[part('A', (1.5, 5.0), (0.0, 0.0)), part('C', (8.45, 5.0), (0.0, -1.5))]))
# 006: r=4.05 co-moving pair moving up at 1.5, hits top wall, T 10
R.append(dict(purpose='P-0047 review. Co-moving A-C pair at r=4.05 both moving up at 1.5 (no relative velocity), T10; checks a pure centre-of-mass drift into the top wall.',
    account='review', cites='P-0047', dur=10.0,
    parts=[part('A', (3.0, 3.0), (0.0, 1.5)), part('C', (7.05, 3.0), (0.0, 1.5))]))
# research: short-range A-C gap below P-0047's edge
R.append(dict(purpose='Research (lab-keystone): A-C pair head-on closing at 0.5 each from r=3.0, T20. Probes the repulsive A-C law below the claimed lower edge 4.0 with motion.',
    account='research', cites=None, dur=20.0,
    parts=[part('A', (4.0, 2.0), (0.0, 0.5)), part('C', (4.0, 5.0), (0.0, -0.5))]))
R.append(dict(purpose='Research (lab-keystone): A-C pair tangential at speed 0.8, r=3.0, T30. Checks the velocity-independent A-C law at 3.0 for long duration.',
    account='research', cites=None, dur=30.0,
    parts=[part('A', (3.0, 4.0), (0.8, 0.0)), part('C', (3.0, 7.0), (-0.8, 0.0))]))
R.append(dict(purpose='Research (lab-keystone): A-C pair at rest at r=2.5, T10. Where a repulsive A-C pair starts to depart from the law at rest.',
    account='research', cites=None, dur=10.0,
    parts=[part('A', (5.0, 5.0), (0.0, 0.0)), part('C', (5.0, 7.5), (0.0, 0.0))]))
R.append(dict(purpose='Research (lab-keystone): A-C pair tangential at speed 1.0, r=3.5, T30. Long-duration moving check just under P-0047 lower edge.',
    account='research', cites=None, dur=30.0,
    parts=[part('A', (2.0, 2.0), (1.0, 0.0)), part('C', (2.0, 5.5), (-1.0, 0.0))]))
R.append(dict(purpose='Research (lab-keystone): A-C pair head-on closing at 0.5 each from r=2.0, T10. Tests whether the repulsive law holds at r=2.0 with approach.',
    account='research', cites=None, dur=10.0,
    parts=[part('A', (4.0, 6.0), (0.0, 0.5)), part('C', (4.0, 8.0), (0.0, -0.5))]))
c_off = (3.0 * c45, 3.0 * s45)
R.append(dict(purpose='Research (lab-keystone): A-C pair at r=3.0 along 45 degrees, A starting near the left-bottom corner moving outward, T30. Wall and oblique geometry at short range.',
    account='research', cites=None, dur=30.0,
    parts=[part('A', (0.5, 1.0), (0.6, 0.8)), part('C', (0.5 + c_off[0], 1.0 + c_off[1]), (-0.4, -0.2))]))

written = []
for i, r in enumerate(R, start=1):
    ps = r['parts']
    sep = math.dist(ps[0]['pos'], ps[1]['pos'])
    for p in ps:
        assert 0.0 <= p['pos'][0] <= 10.0 and 0.0 <= p['pos'][1] <= 10.0, ('out of chamber', i, p)
    if r['account'] == 'review':
        assert 4.0 <= sep <= 7.0, ('review run out of P-0047 domain', i, sep)
    doc = {
        'request_id': '2026-12-11/r2/lab-keystone/%03d' % i,
        'lab': 'lab-keystone',
        'account': r['account'],
        'purpose': r['purpose'][:500],
        'setup': {'particles': ps, 'duration': r['dur'], 'sample_dt': DT},
        'instruments': ['tracker', 'census'],
    }
    if r['cites']:
        doc['cites_paper'] = r['cites']
    cost = 1 + K * len(ps) * r['dur']
    path = os.path.join(OUT, '%03d.json' % i)
    with open(path, 'w') as f:
        json.dump(doc, f, indent=2)
        f.write('\n')
    written.append((i, r['account'], round(sep, 3), r['dur'], round(cost, 2)))
for w in written:
    print('request %03d account=%s sep=%.3f T=%.1f cost=%.2f' % w)
print('review total', round(sum(w[4] for w in written if w[1] == 'review'), 2),
      'research total', round(sum(w[4] for w in written if w[1] == 'research'), 2))
