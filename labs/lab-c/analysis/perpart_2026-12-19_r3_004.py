import json, math, sys
sys.path.insert(0, '/tmp/lc_scratch')
import importlib.util
spec = importlib.util.spec_from_file_location('nb', '/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-c/analysis/nbody_pairlaw_stdlib.py')
src = open('/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-c/analysis/nbody_pairlaw_stdlib.py').read().replace('\nmain()\n', '\n')
ns = {}; exec(compile(src, 'nb', 'exec'), ns)
root, req_p, res_p = sys.argv[1:4]
req = json.load(open(f"{root}/{req_p}")); res = json.load(open(f"{root}/{res_p}"))
setup = req["setup"]; pred = ns['simulate'](setup["particles"], setup["duration"], setup["sample_dt"])
for tmax in (0.5, 1.0, 2.0):
    print('window t<=', tmax)
    for pid in range(len(setup['particles'])):
        se = 0; c = 0
        for k, s in enumerate(res['samples']):
            if s['t'] > tmax + 1e-9: break
            p = s['particles'][pid]; q = pred[k][pid]
            se += (p['pos'][0]-q[0])**2 + (p['pos'][1]-q[1])**2; c += 1
        sp = setup['particles'][pid]['species']
        print(f"  id{pid} {sp}: rmse/L {math.sqrt(se/c)/10:.4f}")
# tracker separation of pair 0-1 over t<=2 vs model
for k in range(0, 101, 10):
    s = res['samples'][k]; a, b = s['particles'][0]['pos'], s['particles'][1]['pos']
    print(f"t={s['t']:.2f} obs sep01 {math.dist(a,b):.3f} model sep01 {math.dist(pred[k][0], pred[k][1]):.3f}")
