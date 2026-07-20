from sdk import run, hash_file, get_next_program, VIRUS_SIGNATURES, VIRUS_NAMES


def watch():
    """
    Tank sits at the screens all night. Nobody hands him a batch this time --
    the feed is live. Programs keep arriving one at a time, and nobody tells him
    how many will come. He watches until the feed goes quiet.

    What you can do:
      get_next_program()  - the next program off the feed,
                            or None when the feed has gone quiet
      hash_file(program)  - its fingerprint
      program.name        - what it calls itself

    VIRUS_SIGNATURES and VIRUS_NAMES are the roster, exactly as in part 2.

    Keep pulling programs until the feed goes quiet, and return a list of the
    NAMES of the viruses you caught, in the order you caught them. If Smith came
    down the feed first and Jones later, that is exactly:

        ["Smith", "Jones"]

    If nothing came down the feed at all, that would be an empty list: []
    """
    caught = []

    return caught


if __name__ == "__main__":
    run(watch, "tank")
