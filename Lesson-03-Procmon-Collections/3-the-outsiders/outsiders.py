from sdk import run


def outsiders(procs):
    """
    Walk the whole model and keep only the processes whose image path does NOT
    start with C:\\Windows. Watch out: paths come in mixed case (C:\\WINDOWS,
    c:\\windows).

    Return a LIST of the PIDs you kept:

        return [pid, pid, ...]
    """
    flagged = []

    return flagged


if __name__ == "__main__":
    run(outsiders, "the-outsiders")
