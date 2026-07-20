from sdk import run, SENSITIVE_PATHS, ALLOWED_VERSIONS


def inspect(request):
    """
    You are given ONE raw HTTP request line as a string, for example:

        "GET /admin HTTP/1.1"

    Every request has the same three parts, in order:
        method   - GET, POST, DELETE, ...
        path     - /home, /admin, /login, ...
        version  - HTTP/1.1, HTTP/1.0, ...

    Do three things:
      1. Split the line into method, path, version.
      2. Add points to `score` for every rule in the rulebook (see the README)
         that the request breaks.
      3. Turn the total score into an alert level and return it:
            score 0-2  -> "CLEAN"
            score 3-5  -> "ALERT"
            score 6+   -> "CRITICAL"

    The sets SENSITIVE_PATHS and ALLOWED_VERSIONS are given to you (imported above).
    """
    score = 0

    # 1) parse the request line, e.g.:  method, path, version = request.split()

    # 2) add points to score, one rule at a time

    # 3) return "CLEAN" / "ALERT" / "CRITICAL" based on score

    return "CLEAN"


if __name__ == "__main__":
    run(inspect)
