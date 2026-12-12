# Scan crowd configs for ones that stay pre-contact (min sep >= 2.5) under lawlib, T10.
import sys, math
sys.path.insert(0, sys.argv[1])
import lawlib

def minsep(pos, vel, sp, T, dt=0.05):
    ms = 1e9
    for _ in range(int(round(T / dt))):
        pos, vel = lawlib.step(pos, vel, sp, dt)
        for i in range(len(pos)):
            for j in range(i + 1, len(pos)):
                ms = min(ms, math.dist(pos[i], pos[j]))
    return ms

def ring(n, R, c=5.0):
    return [[c + R * math.cos(2*math.pi*k/n), c + R*math.sin(2*math.pi*k/n)] for k in range(n)]

def tang(pos, s, c=5.0):
    return [[-s*(p[1]-c)/ math.dist(p,[c,c]), s*(p[0]-c)/math.dist(p,[c,c])] for p in pos]

sp4 = ["A","B","C","A"]
for side in [6.0, 7.0]:
    for s in [0.0, 0.3, 0.6]:
        p = [[5-side/2,5-side/2],[5+side/2,5-side/2],[5+side/2,5+side/2],[5-side/2,5+side/2]]
        v = tang(p, s)
        print(f"4mix square {side} s{s}: minsep {minsep(p, v, sp4, 10):.2f}")
sp8 = ["A","B","C","A","B","C","A","B"]
for R in [4.0, 4.5]:
    for s in [0.0, 0.4, 0.8]:
        p = ring(8, R); v = tang(p, s)
        print(f"8mix ring R{R} s{s}: minsep {minsep(p, v, sp8, 10):.2f}")
