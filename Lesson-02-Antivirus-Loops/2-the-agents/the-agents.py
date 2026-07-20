from sdk import run, hash_file, VIRUS_SIGNATURES, VIRUS_NAMES, Program


def scan(programs):
    """
    One virus was the easy night. Now you hold the whole roster.

    VIRUS_SIGNATURES is a list of fingerprints of known viruses.
    VIRUS_NAMES is their names, in the same order:
        the virus with fingerprint VIRUS_SIGNATURES[i] is called VIRUS_NAMES[i]

    It is no longer enough to say "this one is hostile". Say WHICH virus it is:

      "INFECTED: Smith"  - its fingerprint matches the virus named Smith
      "CLEAN"            - it matches nobody on the roster

    What you can do with a program:
      hash_file(program)  - its fingerprint
      program.name        - what it calls itself

    Return a list with one verdict per program, in the same order they came.
    With 4 programs where the second carries Brown, that would be exactly:

        ["CLEAN", "INFECTED: Brown", "CLEAN", "CLEAN"]
    """
    verdicts = []

    return verdicts


if __name__ == "__main__":
    run(scan, "the-agents")
