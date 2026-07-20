# -*- coding: utf-8 -*-
"""Instructor solution -- Part 1. Run from the lesson root: python solutions/the-construct_solution.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from av_engine import run, hash_file, VIRUS_SIGNATURE, Program


def scan(programs):
    verdicts = []
    for program in programs:
        fingerprint = hash_file(program)
        if fingerprint == VIRUS_SIGNATURE:
            verdicts.append("INFECTED")
        else:
            verdicts.append("CLEAN")
    return verdicts


if __name__ == "__main__":
    run(scan, "the-construct")
