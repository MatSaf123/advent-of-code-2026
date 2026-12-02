import os
from pathlib import Path

WAYPOINTS = ["r", "o", "y", "g", "b", "v"]


def solve(program: str | None = None) -> int:

    if program is None:
        path = Path(os.path.dirname(__file__), "input.txt")
        with open(path, "r") as f:
            program = f.read()

    i = 0
    for idx, c in enumerate(program):
        found = False
        # NOTE: Start by doing a step, not by checking where we are
        while not found:
            i += 1
            wp = WAYPOINTS[i % 6]
            if wp == c:
                found = True

    result = i

    print(result)

    return result


solve()
