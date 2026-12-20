"""Build out/papers/P-0050/claim.json from the in-domain validation rows (/tmp/p0050_val.json).
Evidence = all in-domain runs with N >= 3, all N = 2 runs with error > 0.1 (the tail), a stride sample of N = 2 runs
at or below 0.1, and every N = 1 run (46 runs, free flight). Errors are those of out/papers/P-0050/model.py."""
import json, jsonschema
d = json.load(open('/tmp/p0050_val.json'))['rows']
ev = []
n2_clean = []
for r in sorted(d, key=lambda r: r['rid']):
    if r['err'] is None:
        continue
    if r['N'] >= 3 or r['N'] == 1:
        ev.append(r['rid']) if r['N'] >= 3 or r['N'] == 1 else None
    elif r['err'] > 0.1:
        ev.append(r['rid'])
    else:
        n2_clean.append(r['rid'])
ev += n2_clean[::max(1, len(n2_clean) // 40)][:40]
ev = sorted(set(ev))
claim = {
    'paper_id': 'P-0050', 'lab': 'lab-keystone',
    'title': 'Charge-mass pair-sum law for A, B, C: 1 to 4 particles, separations 5 to 9, moving, durations to 100; supersedes P-0043 and P-0044',
    'claims': [{
        'claim_id': 'P-0050-c1',
        'statement': ('Particles of species A, B and C, one to four, with every initial pairwise separation in [5, 9], any initial '
                      'velocity (evidence to speed 8.6) and duration (evidence to 100): one pair-sum law, a_i = q_i q_j K(r) / (r^2.5 m_i), '
                      'with one K(r) table and species charges and masses, predicts tracker positions to RMSE/L 0.1 or better in about 91 '
                      'percent of runs. The median run is at the tracker noise floor (RMSE/L 0.005). The tail (about 9 percent above 0.1, '
                      'max 0.39) consists of runs in which a pair comes within about 2.5 of another during the run; post-approach outcomes '
                      'are not predicted. Predicted positions use the pair law from initial conditions only.'),
        'domain': {'species': ['A', 'B', 'C'], 'r_range': [5.0, 9.0], 'max_particles': 4},
        'predicted_error': 0.1,
        'evidence': ev,
    }],
    'cites': ['P-0036', 'P-0037', 'P-0043', 'P-0044'],
    'supersedes': ['P-0043', 'P-0044'],
}
s = json.load(open('protocol/claim.schema.json'))
jsonschema.validate(claim, s)
json.dump(claim, open('out/papers/P-0050/claim.json', 'w'), indent=2)
print('evidence ids:', len(ev), ' N>=3 or N=1:', sum(1 for r in d if (r['N'] >= 3 or r['N'] == 1)),
      ' tail N=2 included:', sum(1 for r in d if r['N'] == 2 and r['err'] and r['err'] > 0.1))
