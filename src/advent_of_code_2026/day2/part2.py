import os
from pathlib import Path

WAYPOINTS = ["r", "o", "y", "g", "b", "v"]


def get_furthest_waypoint_idx(c: str, program: str, offset: int) -> int:
    # Compute distances relative from c
    n = len(WAYPOINTS)
    current_waypoint_idx = next(pair for pair in enumerate(WAYPOINTS) if pair[1] == c)[
        0
    ]
    distances_map = {
        char: dist + 1
        for (dist, char) in enumerate(
            [
                WAYPOINTS[(i + 1) % n]
                for i in range(current_waypoint_idx, current_waypoint_idx + n)
            ]
        )
    }
    distances = [distances_map[c] for c in program]

    # Find the first max distance value idx
    target_idx = -1
    max = 0
    for idx, d in enumerate(distances):
        if idx < offset:
            continue
        if d > max:
            target_idx = idx
            max = d

    return target_idx


def rearrange(program: str) -> str:
    chars = list(program)

    # Always start at a red waypoint
    if "r" not in chars:
        raise Exception("No red waypoint, expected one to start on it")
    if chars[0] != "r":
        red_idx = next(pair for pair in enumerate(chars) if pair[1] == "r")[0]
        chars[red_idx] = chars[0]
        chars[0] = "r"

    for idx, c in enumerate(chars):
        if idx == len(program) - 1:
            break

        target_idx = get_furthest_waypoint_idx(c, "".join(chars), idx + 1)

        # Swap values
        temp = chars[idx + 1]
        chars[idx + 1] = chars[target_idx]
        chars[target_idx] = temp

    return "".join(chars)


def solve(program: str | None = None) -> int:

    if program is None:
        path = Path(os.path.dirname(__file__), "input.txt")
        with open(path, "r") as f:
            program = f.read()

    program = rearrange(program)

    i = 0
    for c in program:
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
