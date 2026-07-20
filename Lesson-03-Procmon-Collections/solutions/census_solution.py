# -*- coding: utf-8 -*-
"""Instructor solution -- Part 2 (the-census).
   Run from the lesson root:  python solutions/census_solution.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                "2-the-census"))

from monitor import run


def census(procs):
    counts = {}
    for p in procs.values():
        counts[p["name"]] = counts.get(p["name"], 0) + 1
    most_common = max(counts, key=counts.get)
    return counts.get("svchost.exe", 0), most_common


if __name__ == "__main__":
    run(census, "the-census")
