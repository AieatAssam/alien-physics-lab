import json, sys
pitch = ("Radial A-A fall from rest at separation 8, duration 5, so the pair stays in the tabulated band (r >= 5.8). "
 "Our same-species law (common K table, equal masses) predicts r = 7.93, 7.70, 7.30, 6.69, 5.81 at t = 1..5. "
 "A 10% change in the A-A force moves r(5) by about 0.26. Falsifier: RMSE/L above 0.02 (3 x the 0.007 we expect at tracker noise 0.05), "
 "or r(5) off the prediction by more than 0.3. A pass means A-A is right at range and contact is the failure; a fail means the force law itself is wrong.")
title = "A-A radial fall from rest at separation 8: is the same-species force right at range?"
particles = [
  {"species":"A","pos":[1.0,5.0],"vel":[0.0,0.0]},
  {"species":"A","pos":[9.0,5.0],"vel":[0.0,0.0]},
]
doc = {"lab":"lab-a","date":"2026-12-12","title":title,"pitch":pitch,
       "setup":{"particles":particles,"duration":5.0,"sample_dt":0.05}}
print("title len", len(title), "pitch len", len(pitch))
assert len(title) <= 120 and len(pitch) <= 600
with open(sys.argv[1], "w") as f:
    json.dump(doc, f, indent=2); f.write("\n")
