"""Writes round-1 (2026-12-01) research request 001 (N=8 B ladder step) and tonight's grant proposal (N=16 B lattice).
Both test pure pair additivity of the B-B law in P-0038 (rho = 0.3505, P-0037 node table) at N = 8 and N = 16, pre-contact.
Layouts and contact margins were checked with nbody_pairsum.py (RK4 step 0.00025; min separation 2.85 for N=8 and 2.58 for N=16
over T = 1.5; all particles inside the chamber)."""
import json, math, os, sys
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
OUT = os.path.join(ROOT, 'out')

lay8 = [[x, y] for y in (2.0, 8.0) for x in (0.05, 3.35, 6.65, 9.95)]
lay16 = [[0.05 + 3.3 * i, 0.05 + 3.3 * j] for i in range(4) for j in range(4)]


def particles(lay):
    return [{'species': 'B', 'pos': [round(x, 6), round(y, 6)], 'vel': [0.0, 0.0]} for x, y in lay]


req = {
    'request_id': '2026-12-01/r1/lab-keystone/001',
    'lab': 'lab-keystone',
    'account': 'research',
    'purpose': ('Pair-additivity ladder, step N=8: eight B particles at rest in two rows of four (spacing 3.3 along x, rows at y 2.0 and 8.0). '
                'Pre-registered prediction: pure pair sum with the P-0038 law (rho 0.3505, P-0037 node table). Decision: rho fit within 2 sigma '
                'of 0.3505 and RMSE/L <= 0.0055; falsifier: RMSE/L > 0.007 or a time-trend in residuals. Pre-contact by design (min sep 2.85).'),
    'setup': {'particles': particles(lay8), 'duration': 1.5, 'sample_dt': 0.00075},
    'instruments': ['tracker'],
}
os.makedirs(os.path.join(OUT, 'requests/2026-12-01/r1/lab-keystone'), exist_ok=True)
json.dump(req, open(os.path.join(OUT, 'requests/2026-12-01/r1/lab-keystone/001.json'), 'w'), indent=2)

grant = {
    'lab': 'lab-keystone',
    'date': '2026-12-01',
    'title': 'Sixteen B on a 4x4 lattice, spacing 3.3, T 1.5: does the pair sum hold at N = 16 to 0.002 of the side?',
    'pitch': ('Pair-additivity at full chamber. Pure pair sum with the P-0038 B-B law (rho 0.3505, P-0037 table) predicts a 16-body lattice '
              'with minimum separation 2.58 through T 1.5 (no contact, all inside the chamber). Tracker, 2000 samples. A global fit of rho '
              'should land at 0.3505 with sigma near 0.002, and residuals should be white. A time-trending residual, or a rho that disagrees '
              'with the 2-body value at more than 3 sigma, falsifies pure pair additivity at N = 16. Icarus-style 4x4 runs (spacing 3.0, T 1) '
              'are at the noise floor; this is the precision test.'),
    'setup': {'particles': particles(lay16), 'duration': 1.5, 'sample_dt': 0.00075},
}
os.makedirs(os.path.join(OUT, 'grants/2026-12-01/proposals'), exist_ok=True)
json.dump(grant, open(os.path.join(OUT, 'grants/2026-12-01/proposals/lab-keystone.json'), 'w'), indent=2)

prereg = {
    'date': '2026-12-01',
    'lab': 'lab-keystone',
    'law': 'pure pair sum, each particle accelerates toward each other with magnitude rho*K(r)/r^2.5; K P-0037 node table; rho = 0.3505',
    'runs': {
        'research 2026-12-01/r1/lab-keystone/001': {'N': 8, 'T': 1.5, 'sample_dt': 0.00075, 'min_sep_pred': 2.854},
        'grant (if awarded) 2026-12-01 proposal': {'N': 16, 'T': 1.5, 'sample_dt': 0.00075, 'min_sep_pred': 2.584},
    },
    'noise_floor_RMSE_over_L': 0.005,
    'decision': 'consistent if |rho_fit - 0.3505| <= 2 sigma and RMSE/L <= 0.0055; falsified if RMSE/L > 0.007 or residual time-trend',
    'note': 'Fits must use the same integrator (H 0.00025) as nbody_pairsum.py; chi2 over x,y of all samples.',
}
json.dump(prereg, open(os.path.join(ROOT, 'out/labs/lab-keystone/analysis/prereg_2026-12-01_round1.json'), 'w'), indent=2)
print('written')
