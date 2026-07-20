# -*- coding: utf-8 -*-
"""Instructor solution -- Part 3 (the-outsiders).
   Run from the lesson root:  python solutions/outsiders_solution.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                "3-the-outsiders"))

from monitor import run


def outsiders(procs):
    flagged = []
    for pid, p in procs.items():
        if not p["path"].lower().startswith("c:\\windows"):
            flagged.append(pid)
    return flagged


if __name__ == "__main__":
    run(outsiders, "the-outsiders")
