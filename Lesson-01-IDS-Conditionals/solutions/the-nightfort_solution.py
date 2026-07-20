# -*- coding: utf-8 -*-
"""Instructor solution -- Part 1. Run from the lesson root: python solutions/the-nightfort_solution.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ids_engine import run, FORBIDDEN_GATE, Visitor


def inspect(visitor: Visitor):
    verdict = "PASS"
    if visitor.seeks == FORBIDDEN_GATE:
        verdict = "ALERT"
    return verdict


if __name__ == "__main__":
    run(inspect, "the-nightfort")
