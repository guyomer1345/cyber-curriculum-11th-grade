from sdk import run, KNOWN_RAIDERS, GUARDED_GATES, Visitor


def inspect(visitor: Visitor):
    """
    Now you have three bells, and the FIRST one you ring is the one that counts:

      "CRITICAL" - a face from the roster of known wildling raiders
      "ALERT"    - a figure making for one of the guarded gates
      "PASS"     - everyone else

    What you can see about a figure:
      visitor.name          - who they are
      visitor.seeks         - which gate they make for (a number)
      visitor.attempts      - how many times they have come at the Wall
      visitor.from_beyond   - True if they come from beyond the Wall
    """
    verdict = "PASS"

    return verdict


if __name__ == "__main__":
    run(inspect, "the-raiders")
