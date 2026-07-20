# -*- coding: utf-8 -*-
"""Instructor solution -- Part 4 (the-lineage).
   Run from the lesson root:  python solutions/lineage_solution.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                "4-the-lineage"))

from monitor import run


def ancestry(start_pid, procs):
    chain = []
    pid = start_pid
    seen = set()
    while pid in procs and pid not in seen:
        seen.add(pid)                    # guard against a cycle
        chain.append(procs[pid]["name"])
        pid = procs[pid]["ppid"]         # the next key is the parent's PID
    return chain


if __name__ == "__main__":
    run(ancestry, "the-lineage")
