# -*- coding: utf-8 -*-
"""Instructor solution -- Part 2. Run from the lesson root: python solutions/the-raiders_solution.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ids_engine import run, KNOWN_RAIDERS, GUARDED_GATES, Visitor


def inspect(visitor: Visitor):
    verdict = "PASS"
    if visitor.name in KNOWN_RAIDERS:
        verdict = "CRITICAL"
    elif visitor.seeks in GUARDED_GATES:
        verdict = "ALERT"
    else:
        verdict = "PASS"
    return verdict


if __name__ == "__main__":
    run(inspect, "the-raiders")
