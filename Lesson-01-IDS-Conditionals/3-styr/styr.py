from sdk import run, GUARDED_GATES, TOO_MANY_KNOCKS, Visitor


def inspect(visitor: Visitor):
    """
    A cunning raider never looks dangerous by a single sign. Ring "ALERT" only
    for a figure who shows EVERY one of these signs at once:

      - a stranger come from beyond the Wall,
      - making for one of the guarded gates,
      - who has come at the Wall far more times than any honest traveler.

    A figure who shows only one or two of these is not enough -> let them PASS.

    What you can see about a figure:
      visitor.name          - who they are
      visitor.seeks         - which gate they make for (a number)
      visitor.attempts      - how many times they have come at the Wall
      visitor.from_beyond   - True if they come from beyond the Wall
    """
    verdict = "PASS"

    return verdict


if __name__ == "__main__":
    run(inspect, "styr")
