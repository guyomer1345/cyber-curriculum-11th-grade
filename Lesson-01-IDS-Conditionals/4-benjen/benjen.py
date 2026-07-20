from sdk import run, SWORN_BROTHERS, KNOWN_RAIDERS, GUARDED_GATES, TOO_MANY_KNOCKS, Visitor


def inspect(visitor: Visitor):
    """
    This time you ring the bell yourself with `return`. The moment you `return`,
    your watch of this figure is over -- you turn to the next, and nothing below
    runs. Use that to settle the most important question FIRST.

    Judge each figure in this order:
      1. one of our sworn brothers -> "PASS"   (and stop -- never raise the alarm on our own)
      2. a face from the raiders   -> "CRITICAL"
      3. the relentless attacker from before (from beyond, guarded gate, far too many tries) -> "ALERT"
      4. anyone else               -> "PASS"

    What you can see about a figure:
      visitor.name          - who they are
      visitor.seeks         - which gate they make for (a number)
      visitor.attempts      - how many times they have come at the Wall
      visitor.from_beyond   - True if they come from beyond the Wall
    """

    return "PASS"


if __name__ == "__main__":
    run(inspect, "benjen")
