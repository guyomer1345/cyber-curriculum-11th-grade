from sdk import run


def outbreak(procs):
    """
    BONUS. Everything you built now works together on one real capture.

    Something on this machine is wrong. One process is spawning copies of a
    program far past anything normal -- an outbreak. Nobody tells you which
    process, which program, or how many. You have the snapshot; find it.

    A path that works (each step is a skill you already have):

      1. CENSUS.  Tally every name (part 2). One name is wildly over-represented
         -- far more copies than anything else. That is what is being spawned.

      2. GATHER.  Collect the PIDs of every process with that name, and look at
         their ppid. They share one parent -- that shared PID is the culprit.

      3. CLIMB.   Look the culprit up in the model (part 4). Climb one more step
         to its own parent to see who set the culprit running in the first place.

    Return four facts as a tuple:

        return (culprit_PID, what_it_spawns, how_many_copies, who_launched_the_culprit)

    'what_it_spawns' and 'who_launched_the_culprit' are NAMES; the other two are
    numbers. The monitor checks each of the four separately, so you can tell
    exactly which part still needs work.
    """
    result = None

    return result


if __name__ == "__main__":
    run(outbreak, "the-outbreak")
