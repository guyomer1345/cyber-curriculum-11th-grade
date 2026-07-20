# -*- coding: utf-8 -*-
"""Instructor solution -- Part 3. Run from the lesson root: python solutions/styr_solution.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ids_engine import run, GUARDED_GATES, TOO_MANY_KNOCKS, Visitor


def inspect(visitor: Visitor):
    verdict = "PASS"
    if (visitor.from_beyond
            and visitor.seeks in GUARDED_GATES
            and visitor.attempts > TOO_MANY_KNOCKS):
        verdict = "ALERT"
    return verdict


if __name__ == "__main__":
    run(inspect, "styr")
