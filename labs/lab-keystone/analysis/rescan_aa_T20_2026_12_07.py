"""Rescan the A-A T=20 run (2026-12-06/r3/lab-keystone/007) on the correct scale (rho near 1.0).

The earlier fit grid (0.344 to 0.356) was the B-B scale and does not contain the A-A coefficient.
Imports the sim/sse helpers from the existing fit script. Run: python3 -I rescan_aa_T20_2026_12_07.py
"""
import importlib.util, math, json
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
spec = importlib.util.spec_from_file_location('fitrho', ROOT + '/labs/lab-keystone/analysis/fit_rho_velocity_2026_12_06.py')
F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)
req, res = F.load('2026-12-06/r3/lab-keystone/007')
setup = req['setup']
best = None
for i in range(-10, 11):
    rho = 1.0 + 0.005 * i
    traj, mind = F.sim(setup, rho)
    s, n = F.sse(res, traj)
    rms = math.sqrt(s / n) / 10.0
    if best is None or rms < best[1]:
        best = (rho, rms, mind)
    print('rho=%.3f judged RMSE/L=%.5f min_sep_in_run=%.3f' % (rho, rms, mind))
print('best', best)
# time-binned residual RMS at best rho over 4 equal bins
traj, mind = F.sim(setup, best[0])
nS = len(res['samples']); bins = [[] for _ in range(4)]
for k, smp in enumerate(res['samples']):
    if k >= len(traj): break
    q = 0.0; c = 0
    for p in smp['particles']:
        if 'pos' not in p: continue
        qq = traj[k][p['id']]
        q += (p['pos'][0] - qq[0]) ** 2 + (p['pos'][1] - qq[1]) ** 2; c += 2
    if c: bins[min(3, k * 4 // nS)].append(q / c)
print('binned residual RMS:', [round(math.sqrt(sum(b) / len(b)), 4) for b in bins if b])
