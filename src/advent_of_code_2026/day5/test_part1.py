from advent_of_code_2026.day5.part1 import div, solve


def test_div():
    assert div("9", "[/2]") == "4"


def test_solve():

    values = "[1]"
    assert solve(values) == 123  # 0, 1, 11, 111 = 123

    values = "[1], [2]"
    assert (
        solve(values) == 1401
    )  # 0, 1, 2, 11, 12, 21, 22, 111, 112, 121, 122, 211, 212, 221, 222  = 1180

    values = "[1], [bksp]"
    assert solve(values) == 123  # 0, 1, 11, 111

    values = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    assert solve(values) == 4268
