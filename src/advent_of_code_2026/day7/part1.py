import os
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Point:
    x: int
    y: int


def solve(input: str | None = None) -> str:

    if input is None:
        path = Path(os.path.dirname(__file__), "input.txt")
        with open(path, "r") as f:
            input = f.read()

    lines: list[str] = [l for l in input.split("\n") if l != ""]
    print(lines)

    # Categorize lines
    is_at_lines = []
    is_from_lines = []
    is_between_lines = []

    for line in lines:
        if "is at" in line:
            is_at_lines.append(line)
        elif "from" in line:
            is_from_lines.append(line)
        elif "between" in line:
            is_between_lines.append(line)
        else:
            raise Exception(f"Unexpected line: {line}")

    points: dict[str, Point] = {}

    for line in is_at_lines:
        name, _, _, coords = line.split(" ")
        x, y = coords.split(",")
        points[name] = Point(x=int(x), y=int(y))

    is_from_lines_left_todo = len(is_from_lines)
    is_between_lines_left_todo = len(is_between_lines)
    shovel_coords = None

    while not shovel_coords:
        # Try to solve as many as possible with the current points that we know. leave the rest for the next iteration

        if is_from_lines_left_todo > 0:
            for line in is_from_lines:
                # e.g. G is +0,-0 from H
                point_name, _, xy, _, relative_point_name = line.split(" ")
                x, y = xy.split(",")
                x, y = int(x), int(y)
                print(f"{point_name=}, {x=}, {y=}, {relative_point_name=}")

                if points.get(point_name, None) is not None:
                    # Already known
                    continue

                match = points.get(relative_point_name, None)
                if match is not None:
                    px = match.x + x
                    py = match.y + y
                    points[point_name] = Point(px, py)
                    is_from_lines_left_todo -= 1

        if is_between_lines_left_todo > 0:
            for line in is_between_lines:
                # e.g. D is between E and B
                point_name, _, _, relative_point_a_name, _, relative_point_b_name = (
                    line.split(" ")
                )
                print(
                    f"{point_name=}, {relative_point_a_name=}, {relative_point_b_name=}"
                )

                if points.get(point_name, None) is not None:
                    # Already known
                    continue

                match_a = points.get(relative_point_a_name, None)
                match_b = points.get(relative_point_b_name, None)
                if match_a is not None and match_b is not None:
                    px = (match_a.x + match_b.x) // 2
                    py = (match_a.y + match_b.y) // 2
                    points[point_name] = Point(px, py)
                    is_between_lines_left_todo -= 1

        print(f"{is_from_lines_left_todo=}, {is_between_lines_left_todo=}")

        shovel_coords = points.get("SHOVEL")

    result = f"{shovel_coords.x},{shovel_coords.y}"

    print(result)

    return result


if __name__ == "__main__":
    solve()
