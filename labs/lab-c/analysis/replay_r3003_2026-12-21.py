import json, math, sys, importlib.util, os
root=sys.argv[1]
def lm(pid):
    s=importlib.util.spec_from_file_location('m'+pid.replace('-','_'), os.path.join(root,'papers',pid,'model.py'))
    m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
m50=lm('P-0050'); m51=lm('P-0051')
def obs(rid):
    d,r,l,n=rid.split('/'); return json.load(open(os.path.join(root,'results',d,r,l,n+'.json')))['samples']
def rmse(a,b):
    se=n=0
    for sa,sb in zip(a,b):
        pa={p['id']:p['pos'] for p in sa['particles']}
        for p in sb['particles']:
            se+=(pa[p['id']][0]-p['pos'][0])**2+(pa[p['id']][1]-p['pos'][1])**2; n+=2
    return math.sqrt(se/n)/10
# replay check
o1=obs('2026-12-20/r2/lab-c/001'); o3=obs('2026-12-20/r3/lab-c/003')
print('r3 003 vs r2 001 observed RMSE/L full:', round(rmse(o1,o3),4), ' t<=1:', round(rmse(o1[:51],o3[:51]),4), ' t<=10:', round(rmse(o1[:501],o3[:501]),4))
