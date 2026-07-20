# -*- coding: utf-8 -*-
"""Instructor solution -- Part 1 (the-suspects).
   Run from the lesson root:  python solutions/suspects_solution.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                "1-the-suspects"))

from monitor import run


def suspects(procs):
    result = []
    for pid in (3992, 4568):
        result.append(procs[pid]["name"])   # one direct jump per key
    return result


if __name__ == "__main__":
    run(suspects, "the-suspects")
