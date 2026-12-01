import os
from collections import Counter
from pathlib import Path


def solve(ids: list[str] | None = None) -> int:

    if ids is None:
        path = Path(os.path.dirname(__file__), "input.txt")
        with open(path, "r") as f:
            ids = f.read().splitlines()

    c = Counter()
    for id in ids:
        c[id] += 1

    nums = [int(n[0]) for n in c.most_common()[::-1][0:3]]  # Least common three
    result = nums[0] * nums[1] * nums[2]

    print(result)
    return result


solve()
