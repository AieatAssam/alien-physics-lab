import sys, math
sys.path.insert(0, sys.argv[1])
import lawlib
base = lawlib.K
variants = {"flat": ("flat", base), "sqrt": ("sqrt", base),
 "strong1.5": ("flat", lambda r, mode="flat": base(r, mode)*(1.5 if r<2.5 else 1.0))}
times = [i*0.05 for i in range(1, 121)]  # to t=6
def run(pos0, vel0, sp, name):
    mode, Kf = variants[name]
    lawlib.K = Kf
    out = lawlib.simulate(pos0, vel0, sp, times, mode)
    lawlib.K = base
    return [math.dist(p[0],p[1]) for p in out]
for speed in [1.0, 1.5, 2.0]:
  for b in [1.5, 2.0, 2.5]:
    for x0,x1 in [(2.0,5.0)]:
      pos0=[[x0,5.0],[x1,5.0+b]]; vel0=[[speed,0.0],[-speed,0.0]]
      rows={}
      for name in variants:
        s = run(pos0, vel0, ["A","B"], name)
        rows[name]=(round(min(s),3), round(s[39],3), round(s[59],3), round(s[119],3))
      print("speed",speed,"b",b,"x0,x1",x0,x1,rows)
