# -*- coding: utf-8 -*-
"""Instructor solution -- Part 3. Run from the lesson root: python solutions/tank_solution.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from av_engine import run, hash_file, get_next_program, VIRUS_SIGNATURES, VIRUS_NAMES


def watch():
    caught = []
    while True:
        program = get_next_program()
        if program is None:
            break
        fingerprint = hash_file(program)
        for i in range(len(VIRUS_SIGNATURES)):
            if fingerprint == VIRUS_SIGNATURES[i]:
                caught.append(VIRUS_NAMES[i])
                break
    return caught


if __name__ == "__main__":
    run(watch, "tank")
