# -*- coding: utf-8 -*-
"""Instructor solution -- Part 5 (http-ids). Run from the lesson root: python solutions/http-ids_solution.py"""
import os, sys
LESSON_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(LESSON_ROOT, "5-http-ids"))

from http_ids_engine import run, SENSITIVE_PATHS, ALLOWED_VERSIONS


def inspect(request):
    score = 0
    method, path, version = request.split()

    if path in SENSITIVE_PATHS:
        score += 4
    if ".." in path:
        score += 6
    if method not in ("GET", "POST"):
        score += 3
    if version not in ALLOWED_VERSIONS:
        score += 3
    if path == "/login":
        score += 1

    if score <= 2:
        return "CLEAN"
    elif score <= 5:
        return "ALERT"
    else:
        return "CRITICAL"


if __name__ == "__main__":
    run(inspect)
