import os
from math import sqrt
from pathlib import Path


def solve(input: str | None = None) -> int:

    # Read input

    if input is None:
        path = Path(os.path.dirname(__file__), "input.txt")
        with open(path, "r") as f:
            input = f.read()

    lines: list[str] = [l for l in input.split("\n") if l != ""]
    print(lines)

    if len(lines) != len(lines[0]):
        raise ValueError("sides must be of equal length, it's supposed to be a square")

    corner_pairs: set[tuple[tuple[int, int], tuple[int, int]]] = set()

    for y in range(len(lines)):
        for x in range(len(lines)):
            c = lines[y][x]
            if c == "#":
                # Go over only the remaining chars in this row. This way corner pairs wont repeat
                for i in range(x + 1, len(lines)):
                    if lines[y][i] == "#":
                        corner_pairs.add(((x, y), (i, y)))

    count = 0
    map_len = len(lines)
    for pair in corner_pairs:
        p1, p2 = pair
        x1, y1 = p1
        x2, y2 = p2
        a = int(sqrt((x2 - x1) ** 2 - (y2 - y1) ** 2))

        if y1 + a >= map_len or y2 + a >= map_len:
            continue

        if lines[y1 + a][x1] == "#" and lines[y2 + a][x2] == "#":
            count += 1

    result = count

    print(result)

    return result


if __name__ == "__main__":
    solve()
