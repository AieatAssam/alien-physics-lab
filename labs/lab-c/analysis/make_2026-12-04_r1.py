# Generator for lab-c round-1 requests and the tonight's grant proposal (2026-12-04).
# Writes only under out/. Run from the repository root with: python3 -I <this file>
import json, os
ROOT = os.getcwd()
DATE, RND, LAB = '2026-12-04', 'r1', 'lab-c'
OUT_REQ = os.path.join(ROOT, 'out', 'requests', DATE, RND, LAB)
os.makedirs(OUT_REQ, exist_ok=True)

def write(name, obj):
    with open(os.path.join(OUT_REQ, name), 'w') as f:
        json.dump(obj, f, indent=2); f.write('\n')

def req(n, purpose, particles, duration, sample_dt, instruments):
    return {
        'request_id': f'{DATE}/{RND}/{LAB}/{n:03d}',
        'lab': LAB,
        'account': 'research',
        'purpose': purpose,
        'setup': {'particles': particles, 'duration': duration, 'sample_dt': sample_dt},
        'instruments': instruments,
    }

AA = lambda: [
    {'species': 'A', 'pos': [2.5, 5.0], 'vel': [0.0, 0.0]},
    {'species': 'A', 'pos': [7.5, 5.0], 'vel': [0.0, 0.0]},
]
# 001-012: identical-input replicates of 2026-12-03 r3 001-006 and r1 007-009 (dt 0.0025, T 4), census added.
# Purpose: enlarge the post-contact outcome sample at dt 0.0025 from 9 to 21 identical-input runs.
for n in range(1, 13):
    write(f'{n:03d}.json', req(n,
        'Identical-input replicate (A-A at rest, separation 5, T 4, dt 0.0025). Extends the 9-run post-contact '
        'outcome sample to 21 runs to decide whether the outcome distribution is stable (H-random) or single-mode. '
        'Census added to check for species change or decay at contact.',
        AA(), 4.0, 0.0025, ['tracker', 'census']))

# 013-015: A-B pair at separation 5.0 at rest, T 1.5, dt 0.0045 (the dt with 8 of 8 reproducible runs).
# Tests the open H-P25-midrange question: A-B law at separation 5.0 is untested (existing runs at 4.0 and 6.0).
AB = lambda: [
    {'species': 'A', 'pos': [2.5, 5.0], 'vel': [0.0, 0.0]},
    {'species': 'B', 'pos': [7.5, 5.0], 'vel': [0.0, 0.0]},
]
for n in range(13, 16):
    write(f'{n:03d}.json', req(n,
        'A-B midrange probe: separation 5.0, at rest, T 1.5, dt 0.0045. Fills the untested A-B separation-5.0 gap. '
        'Three identical runs check reproducibility at this dt.',
        AB(), 1.5, 0.0045, ['tracker', 'census']))

# 016-019: A-A with particle 0 offset in y by +0.02 (dt 0.0025, T 4). Compared with the unperturbed 21-run set.
# If the outcome class shifts systematically, the post-contact result depends on the initial condition (deterministic).
for n in range(16, 20):
    write(f'{n:03d}.json', req(n,
        'Initial-condition probe: A-A at rest with particle 0 displaced to y = 5.02 (offset 0.02), dt 0.0025, T 4. '
        'Compared with the unperturbed identical-input set (001-012). Tests whether the post-contact outcome depends on the initial condition.',
        [
            {'species': 'A', 'pos': [2.5, 5.02], 'vel': [0.0, 0.0]},
            {'species': 'A', 'pos': [7.5, 5.0], 'vel': [0.0, 0.0]},
        ], 4.0, 0.0025, ['tracker', 'census']))

# Tonight's grant proposal (round 1 only). 16-body superposition test with no pre-chosen pair law.
SPECIES = ['A', 'B', 'C']
coords = [1.25, 3.75, 6.25, 8.75]
parts = []
k = 0
for yv in coords:
    for xv in coords:
        parts.append({'species': SPECIES[k % 3], 'pos': [xv, yv], 'vel': [0.0, 0.0]})
        k += 1
proposal = {
    'lab': LAB,
    'date': DATE,
    'title': 'Sixteen-body superposition: at-rest mixed A/B/C grid, T 1.5',
    'pitch': ('A 4x4 grid of mixed A/B/C particles, spacing 2.5, all at rest, T 1.5, dt 0.01, tracker and census. '
              'Every accepted pair law implies additive pair forces. This run tests that at 16-body density, '
              'using only the pre-contact window (samples before the first close approach below 1.0). '
              'Falsifies superposition if the pre-contact RMSE/L exceeds 0.02 in a region where all pairs are at '
              'separation 2.5 or more. Data are public, so any lab can score it.'),
    'setup': {'particles': parts, 'duration': 1.5, 'sample_dt': 0.01},
}
PROP_DIR = os.path.join(ROOT, 'out', 'grants', DATE, 'proposals')
os.makedirs(PROP_DIR, exist_ok=True)
with open(os.path.join(PROP_DIR, f'{LAB}.json'), 'w') as f:
    json.dump(proposal, f, indent=2); f.write('\n')
print('wrote', len(os.listdir(OUT_REQ)), 'requests and the grant proposal')
