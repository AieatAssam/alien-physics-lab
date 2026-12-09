import json, os, math
OUT = "/home/runner/work/alien-physics-lab/alien-physics-lab/out/requests/2026-12-09/r3/lab-b"
os.makedirs(OUT, exist_ok=True)
P = lambda s, x, y, vx, vy: {"species": s, "pos": [x, y], "vel": [vx, vy]}
K = 0.02
reqs = [
 ("001", "grant", "Grant main event: six mixed moving particles (A,B,C,A,B,C), gaps 0.7 to 1.5, T 12, tracker. Tests whether pass-through holds in a crowd and whether drift is pair-local.",
  [P("A",4.0,5.0,0.3,0.0),P("B",4.9,5.0,-0.3,0.0),P("C",4.45,5.9,0.0,-0.2),P("A",5.5,4.2,-0.1,0.3),P("B",3.5,4.3,0.2,0.2),P("C",5.0,6.4,0.0,0.0)], 12.0, 0.02),
 ("002", "grant", "Grant follow-up at exam scale: eight mixed moving particles, spacing 1.2 to 1.5, T 30, tracker. Long-run crowd drift for the exam regime (open question 5).",
  [P("A",2.5,4.0,0.15,0.1),P("B",3.8,4.0,-0.15,0.1),P("C",5.1,4.0,0.15,-0.1),P("A",6.4,4.0,-0.15,0.1),
   P("B",2.5,5.2,0.1,-0.15),P("C",3.8,5.2,-0.1,0.15),P("A",5.1,5.2,0.1,0.1),P("B",6.4,5.2,-0.1,-0.1)], 30.0, 0.05),
 ("003", "research", "Repulsive A-C pair, both moving, separation 1.5, T 20. Long-duration check of the repulsive channel (open question 4).",
  [P("A",3.0,5.0,0.2,0.3),P("C",4.5,5.0,-0.1,-0.2)], 20.0, 0.05),
 ("004", "research", "Repulsive B-C pair, both moving, separation 1.5, T 20. Repulsive channel for the B-C product.",
  [P("B",3.0,3.0,0.3,0.0),P("C",4.5,3.2,-0.2,0.1)], 20.0, 0.05),
 ("005", "research", "Three mixed moving particles A,B,C, separations 1.8 to 2.2, T 10. Pair-local drift test at moderate range.",
  [P("A",2.0,2.0,0.3,0.1),P("B",3.8,2.5,-0.2,0.2),P("C",2.8,4.0,0.1,-0.2)], 10.0, 0.05),
 ("006", "research", "Three mixed moving particles A,A,B, separations 1.8 to 2.0, T 10. Same-species-heavy triple.",
  [P("A",6.0,6.0,-0.2,0.1),P("A",7.8,6.3,0.1,-0.3),P("B",6.6,7.9,0.0,-0.2)], 10.0, 0.05),
 ("007", "research", "Three particles A,B,C at rest, separations 3.0 to 3.4, T 30. Far-field long run with no close approach: tests whether drift needs a sub-1 approach.",
  [P("A",2.0,7.0,0.0,0.0),P("B",5.0,7.0,0.0,0.0),P("C",3.5,4.0,0.0,0.0)], 30.0, 0.05),
 ("008", "research", "Two A-B particles moving, separation 4.0, T 30. Long-range A-B attraction at r 4 for the full exam duration.",
  [P("A",2.0,2.0,0.2,0.2),P("B",6.0,2.0,-0.2,0.2)], 30.0, 0.05),
 ("009", "research", "Four mixed moving particles A,B,C,A, separations 1.5 to 1.9, T 20. Exam-size four-body run.",
  [P("A",3.0,3.0,0.2,0.0),P("B",4.5,3.0,-0.1,0.2),P("C",3.5,4.6,0.0,-0.2),P("A",6.5,6.0,-0.2,-0.1)], 20.0, 0.05),
 ("010", "research", "Eight mixed moving particles, spacing 1.2, T 5. Short exam-size crowd, all species.",
  [P("A",3.0,3.5,0.15,0.0),P("B",4.2,3.5,-0.15,0.0),P("C",5.4,3.5,0.15,0.0),P("A",6.6,3.5,-0.15,0.0),
   P("B",3.0,4.7,0.0,-0.15),P("C",4.2,4.7,0.0,0.15),P("A",5.4,4.7,0.1,-0.1),P("B",6.6,4.7,-0.1,0.1)], 5.0, 0.02),
 ("011", "research", "Six mixed moving particles in two triangles (A,B,C each), sides 1.0 to 1.4, T 10. Two separated clusters.",
  [P("A",2.0,2.0,0.2,0.1),P("B",3.0,2.2,-0.1,0.2),P("C",2.5,3.3,0.0,-0.2),
   P("A",6.0,6.0,-0.2,-0.1),P("B",7.0,6.2,0.1,-0.2),P("C",6.5,7.3,0.2,0.0)], 10.0, 0.05),
 ("012", "research", "Three mixed moving particles A,B,C, separations 2.2 to 2.4, T 30. Exam-length triple in the far field.",
  [P("A",1.5,8.0,0.3,-0.2),P("B",3.8,8.0,-0.2,0.1),P("C",2.5,6.0,0.1,0.2)], 30.0, 0.05),
]
for num, acct, purpose, parts, T, dt in reqs:
    assert len(purpose) <= 500
    for p in parts:
        assert 0 <= p["pos"][0] <= 10 and 0 <= p["pos"][1] <= 10, (num, p)
    n = len(parts)
    d = min(math.dist(parts[i]["pos"], parts[j]["pos"]) for i in range(n) for j in range(i+1, n)) if n > 1 else None
    assert T / dt <= 2000
    cost = 1 + K * n * T
    doc = {"request_id": f"2026-12-09/r3/lab-b/{num}", "lab": "lab-b", "account": acct,
           "purpose": purpose, "setup": {"particles": parts, "duration": T, "sample_dt": dt},
           "instruments": ["tracker"]}
    with open(os.path.join(OUT, f"{num}.json"), "w") as f:
        json.dump(doc, f, indent=2); f.write("\n")
    print(num, acct, f"N={n} T={T} dt={dt} mind={d:.2f} cost={cost:.2f}")
