from advent_of_code_2026.day4.part1 import solve, get_instruction_len


def test_get_shortest_instruction():
    assert get_instruction_len("rgbrgbrgbr") == 3  # rgb
    assert get_instruction_len("?rv") == 2  # vr
    assert get_instruction_len("o??v???y") == 5  # ovyvo
    assert get_instruction_len("??b?????") == 1  # b
    assert get_instruction_len("???") == 1  # b, v, g...


def test_solve():
    input = [
        "rgbrgbrgbr",
        "?rv",
        "o??v???y",
        "??bg?v??",
        "??b?????",
        "???",
    ]
    assert solve(input) == 3 + 2 + 5 + 4 + 1 + 1
