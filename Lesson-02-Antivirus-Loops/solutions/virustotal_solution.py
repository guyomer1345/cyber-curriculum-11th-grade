# -*- coding: utf-8 -*-
"""Instructor solution -- Part 4 (bonus). Run from the lesson root:
   python solutions/virustotal_solution.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                "4-virustotal"))

from vt_engine import run, query_virustotal, get_next_hash, act


def parse_verdict(response):
    stats = response["data"]["attributes"]["last_analysis_stats"]
    return stats["malicious"], stats["suspicious"]


def decide(malicious, suspicious):
    if malicious == 0 and suspicious == 0:
        return "ALLOW"
    if malicious >= 5:
        return "DELETE"
    return "QUARANTINE"


def scan_stream():
    while True:
        file_hash = get_next_hash()
        if file_hash is None:
            break
        report = query_virustotal(file_hash)
        malicious, suspicious = parse_verdict(report)
        action = decide(malicious, suspicious)
        act(file_hash, action)


if __name__ == "__main__":
    run(parse_verdict, decide, scan_stream)
