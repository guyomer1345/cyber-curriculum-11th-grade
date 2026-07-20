from sdk import run, hash_file, VIRUS_SIGNATURE, Program


def scan(programs):
    """
    You are the Operator. A batch of programs is loaded in the system, and one of
    them is a virus wearing an ordinary program's face. You cannot tell by looking
    -- only by the fingerprint.

    Go over every program and decide:

      "INFECTED"  - its fingerprint matches the virus you know
      "CLEAN"     - everything else

    What you can do with a program:
      hash_file(program)  - its fingerprint (a long string of hex)
      program.name        - what it calls itself

    VIRUS_SIGNATURE is the fingerprint of the one virus you know.

    Return a list with one verdict per program, in the same order they came.
    With 4 programs where the third is the virus, that would be exactly:

        ["CLEAN", "CLEAN", "INFECTED", "CLEAN"]
    """
    verdicts = []

    return verdicts


if __name__ == "__main__":
    run(scan, "the-construct")
