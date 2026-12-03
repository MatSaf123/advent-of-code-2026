import os
from pathlib import Path


def check_for_squares(x: int, y: int, lines: list[str]) -> int:
    if lines[y][x] != "#":
        raise ValueError(f"Expected # at {x=}{y=}")

    map_size = len(lines)
    max_available_side = min(map_size - y, map_size - x)
    count = 0
    for i in range(1, max_available_side):
        right = lines[y][x + i]
        bottom = lines[y + i][x]
        diag = lines[y + i][x + i]
        if right == "#" and bottom == "#" and diag == "#":
            count += 1

    return count


def solve(input: str | None = None) -> int:

    if input is None:
        path = Path(os.path.dirname(__file__), "input.txt")
        with open(path, "r") as f:
            input = f.read()

    lines: list[str] = [l for l in input.split("\n") if l != ""]
    print(lines)

    if len(lines) != len(lines[0]):
        raise ValueError("sides must be of equal length, it's supposed to be a square")

    sum = 0
    for y_idx, l in enumerate(lines):
        for x_idx, c in enumerate(l):
            if c == "#":
                sum += check_for_squares(x_idx, y_idx, lines)

    result = sum

    print(result)

    return result


if __name__ == "__main__":
    solve()
