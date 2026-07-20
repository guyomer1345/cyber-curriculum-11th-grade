from sdk import run


def suspects(procs):
    """
    You are at the monitor. In front of you is a snapshot of one machine: every
    process that was alive at that instant, held in a dict keyed by PID.

        procs[pid] -> {'name','ppid','user','integrity','cmd','path','company'}

    Two processes look worth a second glance. You are handed only their keys:

        PID 3992   and   PID 4568

    A dict does not make you search. You jump straight to a process by its key:

        procs[3992]           -> that process's record (a dict of its fields)
        procs[3992]['name']   -> its name
        procs[3992]['user']   -> who is running it

    Pull up both suspects. Look at each one's name, user and command line for
    yourself. Then return their two NAMES, in order, as a list:

        return [name_of_3992, name_of_4568]

    With no loop and no scanning -- two direct jumps to two keys.
    """
    names = []

    return names


if __name__ == "__main__":
    run(suspects, "the-suspects")
