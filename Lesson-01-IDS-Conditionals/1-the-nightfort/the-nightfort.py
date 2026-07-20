from sdk import run, FORBIDDEN_GATE, Visitor


def inspect(visitor: Visitor):
    """
    You hold the watch. For each figure, decide if to ring the bell:

      "ALERT"  - a figure heading somewhere no honest soul should go
      "PASS"   - everyone else

    What you can see about a figure:
      visitor.name          - who they are
      visitor.seeks         - which gate they make for (a number)
      visitor.attempts      - how many times they have come at the Wall
      visitor.from_beyond   - True if they come from beyond the Wall
    """
    verdict = "PASS"
    
    return verdict


if __name__ == "__main__":
    run(inspect, "the-nightfort")
