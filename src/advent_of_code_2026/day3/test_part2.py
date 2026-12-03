from advent_of_code_2026.day3.part2 import check_for_squares, solve


def test_check_for_squares():

    lines = [
        "#...#",
        ".....",
        ".....",
        ".....",
        "#...#",
    ]

    assert check_for_squares(0, 0, lines) == 1

    lines = [
        "#...#",
        ".....",
        ".....",
        ".....",
        "....#",
    ]

    assert check_for_squares(0, 0, lines) == 0

    lines = [
        ".#..#",
        ".....",
        ".....",
        ".#..#",
        ".....",
    ]

    assert check_for_squares(1, 0, lines) == 1

    lines = [
        ".....",
        ".....",
        ".##..",
        ".##..",
        ".....",
    ]

    assert check_for_squares(1, 2, lines) == 1

    lines = [
        "#.###",
        ".##.#",
        "##.##",
        ".#.#.",
        ".##.#",
    ]

    assert check_for_squares(0, 0, lines) == 0
    assert check_for_squares(1, 1, lines) == 1

    lines = [
        "..#....",
        "....#..",
        ".#....#",
        "...#...",
        "#....#.",
        "..#....",
        "....#..",
    ]

    assert check_for_squares(2, 0, lines) == 2


def test_solve():
    input = """
#...#
.....
.....
.....
#...#
"""
    assert solve(input) == 1

    input = """
#.###
.##.#
##.##
.#.#.
.##.#
"""
    assert solve(input) == 1

    input = """
#..#
.##.
.##.
#..#
"""
    assert solve(input) == 2

    input = """
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
"""
    assert solve(input) == 2

    input = """
#.#.#
.....
#.#.#
.....
#.#.#
"""

    assert solve(input) == 5

    input = """
#####
#####
#####
#####
#####
"""

    assert solve(input) == 30


#     input = """
# ..#....
# ....#..
# .#....#
# ...#...
# #....#.
# ..#....
# ....#..
# """
# assert solve(input) == 6
