import os
from pathlib import Path


def check_instruction_len(barcode: str, il: int) -> bool:

    # If all are true, instruction is valid.
    # This is a bruteforce approach that creates an array of booleans
    # with len equal to the input barcode
    flags = [False] * len(barcode)

    for i, c in enumerate(barcode):
        if flags[i] == True:
            # We already tested and confirmed this char
            continue
        if c == "?":
            # We can't test this char
            continue

        for j in range(i, len(barcode), il):
            """
            We are on `barcode[i]`. `c` is the current char.
            We want to check if every `il` jump (`barcode[i+il]`, `barcode[i+ 2*il]`,...) 
            we'll find either a `?` or a char matching the current `c` (barcode[i]).
            """
            is_blank = barcode[j] == "?"
            is_match = barcode[j] == c

            if not is_blank and not is_match:
                return False
            else:
                flags[j] = True

    # `False` flag is allowed only if it's a `?`, which can be filled with anything
    for c, f in zip(barcode, flags):
        if c != "?" and f is False:
            return False

    return True


def get_instruction_len(barcode: str) -> int:
    # Try out all possible instruction lens
    start = 1
    end = len(barcode) + 1  # End not inclusive
    for l in range(start, end):
        result = check_instruction_len(barcode, l)
        if result:
            return l
    raise Exception(f"No solution found for {barcode}, got to {len(barcode)} len")


def solve(lines: list[str] | None = None) -> int:

    if lines is None:
        path = Path(os.path.dirname(__file__), "input.txt")
        with open(path, "r") as f:
            input = f.read()
            lines: list[str] = [l for l in input.split("\n") if l != ""]

    print(lines)

    result = 0
    for line in lines:
        result += get_instruction_len(line)

    print(result)

    return result


solve()
