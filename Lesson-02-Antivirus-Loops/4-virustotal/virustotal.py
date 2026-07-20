from sdk import run, query_virustotal, get_next_hash, act


def parse_verdict(response):
    """
    VirusTotal answers with a huge report. Almost none of it matters to you.
    Everything you need sits in one small dictionary, three levels down:

        response["data"]["attributes"]["last_analysis_stats"]

    That dictionary counts how the engines voted. For a nasty file it looks
    something like this:

        {"malicious": 62, "suspicious": 0, "undetected": 5, "harmless": 0,
         "timeout": 0, "failure": 0, "type-unsupported": 0}

    Dig it out and return exactly two numbers from it, in this order:

        (malicious, suspicious)

    For the report above, that is exactly:  (62, 0)
    """


def decide(malicious, suspicious):
    """
    Now judge the file. You have three actions, and you must return one of them
    as a string:

      "ALLOW"       - no engine flagged it at all:  malicious == 0 and suspicious == 0
      "DELETE"      - many engines agree it is hostile:  malicious >= 5
      "QUARANTINE"  - anything in between

    So decide(0, 0) is "ALLOW", decide(62, 0) is "DELETE", decide(2, 0) is
    "QUARANTINE".

    Why the middle one exists: two hits out of seventy is not proof. It may be a
    FALSE ALARM on a perfectly good file, and destroying a good file breaks the
    machine you are meant to protect. When you are not sure, you hold it -- you
    do not destroy it.
    """


def scan_stream():
    """
    Now be the antivirus. Files keep arriving until the feed goes quiet.

    What you can do:
      get_next_hash()              - the next file's fingerprint,
                                     or None when the feed has gone quiet
      query_virustotal(file_hash)  - VirusTotal's report for that fingerprint
      act(file_hash, action)       - carry out your decision on the file

    For every file that arrives: ask VirusTotal, parse the report, decide, and act.
    This function does not return anything -- acting on each file IS the job.
    """


if __name__ == "__main__":
    run(parse_verdict, decide, scan_stream)
