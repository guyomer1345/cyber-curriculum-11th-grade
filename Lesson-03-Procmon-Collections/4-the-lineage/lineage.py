from sdk import run


def ancestry(start_pid, procs):
    """
    Every process has a parent -- the process that launched it -- named by its
    ppid. The parent is itself a process, with a parent of its own. Follow that
    line up far enough and you reach the root of the machine.

    This is the move only a dict makes easy: the NEXT key you look up is computed
    from the record you just found.


    Return the chain of NAMES, from the starting process up to the root:

        return ['thisproc.exe', 'itsparent.exe', ..., 'root.exe']

    You are asked for the ancestry of one process; the monitor tells you which.

    """
    chain = []
    
    return chain


if __name__ == "__main__":
    run(ancestry, "the-lineage")

