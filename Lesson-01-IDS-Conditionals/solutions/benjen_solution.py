# -*- coding: utf-8 -*-
"""Instructor solution -- Part 4. Run from the lesson root: python solutions/benjen_solution.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ids_engine import run, SWORN_BROTHERS, KNOWN_RAIDERS, GUARDED_GATES, TOO_MANY_KNOCKS, Visitor


def inspect(visitor: Visitor):
    if visitor.name in SWORN_BROTHERS:
        return "PASS"
    if visitor.name in KNOWN_RAIDERS:
        return "CRITICAL"
    if (visitor.from_beyond
            and visitor.seeks in GUARDED_GATES
            and visitor.attempts > TOO_MANY_KNOCKS):
        return "ALERT"
    return "PASS"


if __name__ == "__main__":
    run(inspect, "benjen")
