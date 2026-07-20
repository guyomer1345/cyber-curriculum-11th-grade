# -*- coding: utf-8 -*-
"""Instructor solution -- Bonus (the-outbreak).
   Run from the lesson root:  python solutions/outbreak_solution.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                "bonus-the-outbreak"))

from monitor import run


def outbreak(procs):
    # 1) census: which name is over-represented
    counts = {}
    for p in procs.values():
        counts[p["name"]] = counts.get(p["name"], 0) + 1
    

    product = max(counts, key=counts.get)

    # 2) gather the copies and find their shared parent (the culprit)
    kids = [pid for pid, p in procs.items() if p["name"] == product]

    culprit = procs[kids[0]]["ppid"]

    # 3) climb one more step: who launched the culprit
    launcher = procs[procs[culprit]["ppid"]]["name"]

    return culprit, product, len(kids), launcher


if __name__ == "__main__":
    run(outbreak, "the-outbreak")
