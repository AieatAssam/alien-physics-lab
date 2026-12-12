# Round-1 design for lab-c 2026-12-12 (research account, budget 40).
# Uses the P-0036 pair-summed law from score_2026-12-11_r2.py (coarse H=0.01 for the contact-free search).
# Usage: python3 design_round1_2026-12-12.py <repo_root> <scorer_path>
import sys, json, math, importlib.util, random, os
import numpy as np
root, scorer = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("sc", scorer); sc = importlib.util.module_from_spec(spec); spec.loader.exec_module(sc)
sc.H = 0.01
L = 10.0
OUT = os.path.join(root, "out/requests/2026-12-12/r1/lab-c")
os.makedirs(OUT, exist_ok=True)


def min_sep_pred(particles, T, dt=0.02):
    setup = {"particles": particles, "duration": T}
    times = [round(i * dt, 6) for i in range(int(round(T / dt)) + 1)]
    pred = sc.predict_path(setup, times)
    n = len(particles)
    return min(math.dist(pred[k, i], pred[k, j]) for k in range(len(times)) for i in range(n) for j in range(i + 1, n))


def write(num, purpose, particles, T, dt, instruments=("tracker",)):
    rid = f"2026-12-12/r1/lab-c/{num:03d}"
    req = {"request_id": rid, "lab": "lab-c", "account": "research", "purpose": purpose,
           "setup": {"particles": particles, "duration": T, "sample_dt": dt}, "instruments": list(instruments)}
    with open(os.path.join(OUT, f"{num:03d}.json"), "w") as f:
        json.dump(req, f, indent=2)
    cost = 1 + 0.02 * len(particles) * T
    print(num, "cost", round(cost, 2), "species", "".join(p["species"] for p in particles))
    return cost


def pl(sp, pos, vel):
    return {"species": sp, "pos": [round(pos[0], 4), round(pos[1], 4)], "vel": [round(vel[0], 4), round(vel[1], 4)]}


def random_layout(species, speed, rng, minsep_target=2.5, tries=400):
    for _ in range(tries):
        parts = []
        ok = True
        for sp in species:
            for _ in range(200):
                p = [rng.uniform(1.0, 9.0), rng.uniform(1.0, 9.0)]
                if all(math.dist(p, q[0]) >= minsep_target for q in parts):
                    break
            else:
                ok = False; break
            th = rng.uniform(0, 2 * math.pi)
            parts.append((p, (speed * math.cos(th), speed * math.sin(th)), sp))
        if not ok:
            continue
        plist = [pl(sp, p, v) for p, v, sp in parts]
        if min_sep_pred(plist, 30.0) >= minsep_target:
            return plist
    return None


if __name__ == "__main__":
    rng = random.Random(20261212)
    total = 0.0
    # 001: B-C staggered geometry of r2/002 at half speed (speed 0.6 -> 0.3). Separates speed from geometry.
    r2 = json.load(open(os.path.join(root, "requests/2026-12-11/r2/lab-c/002.json")))
    p001 = [dict(p, vel=[p["vel"][0] * 0.5, p["vel"][1] * 0.5]) for p in r2["setup"]["particles"]]
    print("001 r2/002 geometry, predicted min sep", round(min_sep_pred(p001, 30.0), 3))
    total += write(1, "B-C staggered pair of r2/002 (same positions) at half speed (0.3 instead of 0.6), T30. "
                      "Separates speed from geometry in the B-C late drift: if late RMSE/L drops to the noise floor "
                      "(r2/002 was 0.0143 at T30), the drift is speed dependent. Falsifier: full-run RMSE/L above 0.012 "
                      "means the drift is geometry or time, not speed.", p001, 30.0, 0.02)
    # 002: A-B pair, slow, separation ~6, tangential offset so the attraction does not collapse within T30 (predicted).
    p002 = [pl("A", (2.0, 4.0), (0.3, 0.0)), pl("B", (7.0, 6.0), (-0.3, 0.0))]
    print("002 A-B predicted min sep", round(min_sep_pred(p002, 30.0), 3))
    total += write(2, "A-B pair (never run at long time away from contact), A at (2,4) moving +0.3 in x, B at (7,6) moving "
                      "-0.3 in x, T30. Tests the attractive A-B pair at slow speed to T30. The law predicts min separation "
                      "above 2.5 (no contact). Falsifier: full-run tracker RMSE/L above 0.012.", p002, 30.0, 0.02)
    # 003: three particles A,B,C at speed 0.3, new seeded geometry (replicates r3/002 with independent layout).
    p003 = random_layout(["A", "B", "C"], 0.3, rng)
    print("003 predicted min sep", round(min_sep_pred(p003, 30.0), 3) if p003 else None)
    total += write(3, "Replicate of r3/002 (three particles A,B,C, speed 0.3) with an independent random layout. "
                      "r3/002 full-run RMSE/L was 0.0140, just above the 0.012 falsifier, with error rising after t 10. "
                      "This run tests whether the three-body slow drift is real or a single-layout fluctuation. "
                      "The law predicts min separation at least 2.5. Falsifier: full-run RMSE/L above 0.012.", p003, 30.0, 0.02)
    # 004: eight particles, all species, speed 0.3, T30 (exam-size crowd). Layout predicted min sep >= 2.5.
    sp8 = ["A", "B", "C", "A", "B", "C", "A", "B"]
    p004 = random_layout(sp8, 0.3, rng, tries=60)
    print("004 predicted min sep", round(min_sep_pred(p004, 30.0), 3) if p004 else None)
    if p004:
        total += write(4, "Eight particles, all species (A,B,C,A,B,C,A,B), speed 0.3 random directions, T30: the exam-size crowd. "
                          "Predicted min pair separation at least 2.5 (no predicted contact). Tests whether the pair-summed law "
                          "holds at the particle count the exam uses. Falsifier: full-run tracker RMSE/L above 0.012.",
                       p004, 30.0, 0.02)
    print("total", round(total, 2))
