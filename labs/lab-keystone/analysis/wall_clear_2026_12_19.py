"""Wall-clear separation check for two-body runs (lab-keystone, 2026-12-19).

Usage: python3 -I wall_clear_2026_12_19.py <result.json> [<result.json> ...]

For each run prints max and min separation overall, and max separation at
times when neither particle is within 0.5 of a wall (the wall-clear window).
Pure python, no numpy.
"""
import json
import math
import sys

L = 10.0
WALL = 0.5


def near_wall(p):
    x, y = p
    return x < WALL or x > L - WALL or y < WALL or y > L - WALL


def analyse(path):
    with open(path) as f:
        d = json.load(f)
    rows = []
    for s in d["samples"]:
        ps = s["particles"]
        a, b = ps[0]["pos"], ps[1]["pos"]
        sep = math.dist(a, b)
        clear = not (near_wall(a) or near_wall(b))
        rows.append((s["t"], sep, clear))
    max_all = max(rows, key=lambda r: r[1])
    min_all = min(rows, key=lambda r: r[1])
    clear_rows = [r for r in rows if r[2]]
    max_clear = max(clear_rows, key=lambda r: r[1]) if clear_rows else None
    print(path)
    print("  max sep %.2f at t %.2f" % (max_all[1], max_all[0]))
    print("  min sep %.3f at t %.2f" % (min_all[1], min_all[0]))
    if max_clear:
        print("  wall-clear max sep %.2f at t %.2f (n clear %d of %d)"
              % (max_clear[1], max_clear[0], len(clear_rows), len(rows)))
    else:
        print("  no wall-clear samples")


if __name__ == "__main__":
    for p in sys.argv[1:]:
        analyse(p)
