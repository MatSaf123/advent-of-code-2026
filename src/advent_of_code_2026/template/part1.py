import os
from pathlib import Path


def solve(input: str | None = None) -> int:

    if input is None:
        path = Path(os.path.dirname(__file__), "input.txt")
        with open(path, "r") as f:
            input = f.read()

    result = -1  # TODO: Implement

    print(result)

    return result


if __name__ == "__main__":
    solve()
