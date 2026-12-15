import os
from collections.abc import Callable
from pathlib import Path


def to_oct(value: str, _button: str) -> str:
    """[oct]"""
    return str(format(int(value), "o"))


def bksp(value: str, _button: str) -> str:
    """[bksp]"""
    if len(value) == 1:
        return "0"
    else:
        return value[:-1]


def turn(value: str, button: str) -> str:
    """[0->9]"""
    source = button[1]
    target = button[4]
    if value == "0":
        return target
    return value.replace(source, target)


def div(value: str, button: str) -> str:
    """[/3], rounded down"""
    divisor = button[2]
    return str(int(value) // int(divisor))


def multiply(value: str, button: str) -> str:
    """[*3]"""
    m = button[2]
    return str(int(value) * int(m))


def add(value: str, button: str) -> str:
    """[2]; concat 1->11->111 not sum 1->2->3"""
    a = button[1]
    if value == "0":
        return a
    return f"{value}{a}"


def get_button_fn(button: str) -> Callable[[str, str], str]:
    if "[" not in button or "]" not in button:
        raise Exception(f'not a button: "{button}"')
    if button == "[oct]":
        return to_oct
    elif button == "[bksp]":
        return bksp
    elif "->" in button:
        return turn
    elif "/" in button:
        return div
    elif "*" in button:
        return multiply
    else:
        return add


def solve(input: str | None = None) -> int:

    if input is None:
        path = Path(os.path.dirname(__file__), "input.txt")
        with open(path, "r") as f:
            input = f.read()

    available_buttons = input.split(" ")
    print(f"{available_buttons=}")
    print("combining...")

    # Get all possible combinations
    combinations: set[tuple[str, str | None, str | None]] = set()
    for b in available_buttons:
        combinations.add((b, None, None))

    for b in available_buttons:
        for bb in available_buttons:
            combinations.add((b, bb, None))

    for b in available_buttons:
        for bb in available_buttons:
            for bbb in available_buttons:
                combinations.add((b, bb, bbb))

    print(f"found {len(combinations)} combinations")

    sum = 0
    seen_values: set[int] = set()

    # No buttons pressed, sum is zero
    seen_values.add(0)

    # Printing
    # final_combinations = {0: (None, None, None)}

    # Compute the sum
    for combination in combinations:
        local = "0"
        for button in combination:
            if button is not None:
                fn = get_button_fn(button)
                local = fn(local, button)

        r = int(local)
        if not int(local) in seen_values:
            # final_combinations[r] = combination
            sum += r
            seen_values.add(r)

    result = sum

    # items = sorted(final_combinations.items(), key=lambda tuple: tuple[0])
    # for k, v in items:
    #     print(k, v)
    # print(result)

    return result


if __name__ == "__main__":
    solve()
