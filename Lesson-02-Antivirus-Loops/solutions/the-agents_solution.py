# -*- coding: utf-8 -*-
"""Instructor solution -- Part 2. Run from the lesson root: python solutions/the-agents_solution.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from av_engine import run, hash_file, VIRUS_SIGNATURES, VIRUS_NAMES, Program


def scan(programs):
    verdicts = []
    for program in programs:
        fingerprint = hash_file(program)
        verdict = "CLEAN"
        for i in range(len(VIRUS_SIGNATURES)):
            if fingerprint == VIRUS_SIGNATURES[i]:
                verdict = "INFECTED: " + VIRUS_NAMES[i]
                break
        verdicts.append(verdict)
    return verdicts


if __name__ == "__main__":
    run(scan, "the-agents")
